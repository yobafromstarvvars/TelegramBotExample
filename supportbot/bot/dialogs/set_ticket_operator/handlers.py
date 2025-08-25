import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List

from aiogram_dialog import DialogManager, ShowMode
from aiogram_dialog.widgets import kbd, input as input_widgets

from aiogram.types import CallbackQuery
from aiogram import types as tg_types
from aiogram import Bot

from supportbot.core.models import dto
from supportbot.core.services import (
    ticket as ticket_srvs,
    message as message_srvs
)

from supportbot.bot.views.ticket import render_employee_ticket
from supportbot.bot.utils.messages import build_employee_ticket_msg_data, build_ticket_msg_data
from supportbot.infrastructure.db.dao.holder import HolderDao
from supportbot.bot.services.message import MessageHandler
from supportbot.bot.services.ticket import add_ticket_employee
from supportbot.bot.states import SetTicketOperatorSG
from supportbot.core.utils.exceptions import (
    DuplicateTicketEmployee,
    ForumNotFound
)

from dishka.integrations.aiogram_dialog import inject
from dishka import FromDishka


logger = logging.getLogger(LoggerNames.DIALOG)



async def message_history_aborted(
    callback: CallbackQuery,
    button: kbd.Button,
    dialog_manager: DialogManager
) -> None:
    """ Delete all ticket history because we go back to the previous step """
    logger.info("Clear the message history")
    del dialog_manager.dialog_data["ticket_history"]
    await dialog_manager.switch_to(SetTicketOperatorSG.ask_send_history)


async def message_history_received(
        message: tg_types.Message,
        widget: input_widgets.MessageInput,
        dialog_manager: DialogManager
) -> None:
    """ Process all messages received after prompting history messages """
    dialog_manager.dialog_data.setdefault("ticket_history", list())
    dialog_manager.dialog_data["ticket_history"].append(
        dto.TgMessage
        .from_aiogram(message)
        .to_full_message(
            sender=dto.User.from_aiogram(message.from_user)
        )
    )
    await message.delete()



@inject
async def set_ticket_history(
    callback: CallbackQuery,
    button: kbd.Button,
    dialog_manager: DialogManager,
    dao: FromDishka[HolderDao]
):
    """ Admin wants to send message history and doesn't need to select separate messages """
    ticket = dialog_manager.middleware_data["ticket"]
    dialog_manager.dialog_data["ticket_history"] = (
        await message_srvs.get_messages_by_ticket_id(ticket.id, dao=dao.message_upserter)
        if button.widget_id == "show_history_yes_btn"
        else []
    )
    await dialog_manager.switch_to(SetTicketOperatorSG.prompt_note)


async def discard_message(
    message: tg_types.Message,
    widget: input_widgets.MessageInput,
    dialog_manager: DialogManager
):
    """ This handler is used to prevent users from sending
    messages when they're not intended to do so """
    await message.delete()



async def on_add_employee_selected(
    callback: CallbackQuery,
    select: kbd.Select,
    dialog_manager: DialogManager,
    employee_id: str
):
    employee_id = int(employee_id)
    dialog_manager.dialog_data["new_ticket_employee"] = dialog_manager.dialog_data["employees_on_page"][employee_id]
    logger.debug("Add employee selected: %s" % dialog_manager.dialog_data["new_ticket_employee"])

    await dialog_manager.switch_to(SetTicketOperatorSG.confirm_add_ticket_operator)



# async def on_add_employee_confirmed(
#         callback: CallbackQuery,
#         button: kbd.Button,
#         dialog_manager: DialogManager,
#         item_id: str
# ):
#     employee = dialog_manager.dialog_data.get("new_ticket_employee")
#     assert employee, ("Failed to find key 'new_ticket_employee' in dialog_data. "
#                             "It should be filled in one of the previous handlers")
#
#     dao: HolderDao = dialog_manager.middleware_data["dao"]
#     ticket: dto.Ticket = dialog_manager.middleware_data["loaded_message"].ticket
#     await ticket_srvs.add_ticket_employee(ticket.id, employee_db_id, dao.ticket_upserter)
#
#     await dialog_manager.switch_to(SetTicketOperatorSG.ask_send_history)



async def on_del_employee_confirmed(dialog_manager: DialogManager, event_update: tg_types.Update, **kwargs):
    employee_db_id = dialog_manager.dialog_data.get("delete_ticket_employee_id")
    assert employee_db_id, ("Failed to find key 'delete_ticket_employee_id' in dialog_data. "
                         "It should be filled in one of the previous handlers")
    dao: HolderDao = dialog_manager.middleware_data["dao"]
    ticket: dto.Ticket = dialog_manager.middleware_data["loaded_message"].ticket
    await ticket_srvs.delete_ticket_employee(ticket.id, employee_db_id, dao.ticket_upserter)

    await event_update.message.answer("Сотрудник успешно удалён из тикета")
    await dialog_manager.done()



async def on_del_employee_selected(
    callback: CallbackQuery,
    select: kbd.Select,
    dialog_manager: DialogManager,
    item_id: str
):
    """ Click on an employee to delete him """
    dialog_manager.dialog_data["delete_ticket_employee_id"] = int(item_id)
    await dialog_manager.switch_to(SetTicketOperatorSG.confirm_delete_ticket_operator)


async def skip_prompt_note_clicked(
        callback: CallbackQuery,
        button: kbd.Button,
        dialog_manager: DialogManager,
):
    """ Skip note prompt, proceed to setting the ticket employee"""
    await set_ticket_employee(dialog_manager)


async def correct_prompt_note_received(
        message: tg_types.Message,
        widget: input_widgets.MessageInput,
        dialog_manager: DialogManager,
) -> None:
    """ Correct note prompt received, proceed to setting the ticket employee"""
    dialog_manager.dialog_data["note_message"] = message
    await set_ticket_employee(dialog_manager)


@inject
async def incorrect_prompt_note_received(
    message: tg_types.Message,
    widget: input_widgets.ManagedTextInput,
    dialog_manager: DialogManager,
    error: ValueError,
    dao: FromDishka[HolderDao]
):
    """ Incorrect note prompt received, proceed to setting the ticket employee"""
    await message.delete()


async def set_ticket_employee(dialog_manager: DialogManager):
    """
    Final handler for setting the ticket employee
    - note_text
    - new_ticket_employee
    - ticket_history
    """

    ticket: dto.Ticket = dialog_manager.middleware_data["ticket"]
    ticket_history: List[dto.Message] = dialog_manager.dialog_data.get("ticket_history", [])
    employee: dto.User = dialog_manager.dialog_data["new_ticket_employee"]
    note_message = dialog_manager.dialog_data.get("note_message")
    dishka = dialog_manager.middleware_data["dishka_container"]

    try:
        await add_ticket_employee(
            ticket=ticket,
            employee_user=employee,
            ticket_messages=ticket_history,
            note_message=note_message,
            dishka=dishka
        )
    except (DuplicateTicketEmployee, ForumNotFound) as e:
        bot: Bot = dialog_manager.middleware_data["bot"]
        chat: dto.Chat = dialog_manager.middleware_data["chat"]
        await bot.send_message(
            chat.tg_id,
            e.notify_user,
            message_thread_id=chat.topic_tg_id
        )

    await dialog_manager.done()
    #
    # dishka = dialog_manager.middleware_data["dishka_container"]
    # ticket = dialog_manager.middleware_data["ticket"]
    #
    # topic_title = "Новый топик"
    # topic_msgs = []
    # if history_text:
    #     topic_title = history_text[:128]
    #     topic_msgs =[
    #         build_employee_ticket_msg_data(
    #             ticket.client,
    #             ticket
    #         ),
    #         build_ticket_msg_data(text=history_text)
    #     ]
    #
    # message_handler = await dishka.get(MessageHandler)
    #
    # topics: List[dto.Topic] = await message_handler.create_topic_for_forums(
    #     topic=dto.Topic(name=topic_title, ticket=ticket),
    #     forums=[dto.Forum(
    #         tg_id=0000,
    #         name="name",
    #         db_id=3,
    #     )],
    #     first_msgs_data=topic_msgs  # when you create topic, you send first message
    # )
    #
    # # await asyncio.sleep(10)
    # # dao = await dishka.get(HolderDao)
    # # last_msg = await dao.message.select_last_tg_msg()
    # # await dao.commit()
    #
    # # await callback.answer("Тикет успешно назначено")
    #
    # await dialog_manager.done(show_mode=ShowMode.DELETE_AND_SEND)
    # print("SEND TO EMPLOYEE!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")



