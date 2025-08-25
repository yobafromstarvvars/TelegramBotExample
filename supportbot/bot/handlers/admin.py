#
# Handlers for admin only
#
import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List

from aiogram import Router, Bot
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, Message
from aiogram.filters import Command
from aiogram_dialog import StartMode, ShowMode, BgManagerFactory

from supportbot.bot.states import SetTicketOperatorSG
from supportbot.bot.keyboards.ticket import SetTicketOperator
from supportbot.bot.views.commands import EDIT_TICKET_EMPLOYEE_COMMAND
from supportbot.core.models import dto
from supportbot.core.services.user import get_designers
from supportbot.bot.dialogs.set_ticket_operator.getter import get_employees
from supportbot.infrastructure.db.dao.holder import HolderDao

from dishka import FromDishka
from dishka.integrations.aiogram import inject




logger = logging.getLogger(LoggerNames.HANDLERS)



async def set_ticket_operator_handler(
        message: Message,
        ticket: dto.Ticket,
        user: dto.User,
        chat: dto.Chat,
        bot: Bot,
        dao: FromDishka[HolderDao],
        bg_manager_factory: BgManagerFactory,
):
    if ticket is None:
        logger.debug("Set operator command but ticket is empty")
        await message.reply("Команда запрещена вне тикета")
        return

    # If there are employees, show a list of assigned employees
    ticket_employees = await dao.user.get_by_ticket(ticket)
    excluded_tg_ids = [user.tg_id]
    ticket_employees = [e for e in ticket_employees if e.tg_id not in excluded_tg_ids]

    # All employees
    employees: List[dto.User] = await get_designers(dao.user_upserter)
    excluded = [user.tg_id, None]  # None excludes non-registered employees
    employees_list = {
        e.employee.id: e
        for e in employees
        if e.tg_id not in excluded
    }

    if ticket_employees:
        # Employees are in a ticket
        start_state = SetTicketOperatorSG.list_current_operators
    elif employees_list:
        # Else, show a list of available employee to choose
        start_state = SetTicketOperatorSG.add_operators
    else:
        # No employees
        await message.answer("Сотрудников для выбора не найдено")
        return

    dialog_manager = bg_manager_factory.bg(
        bot=bot,
        user_id=user.tg_id,
        chat_id=chat.tg_id,
        thread_id=chat.topic_tg_id
    )
    await dialog_manager.start(
        state=start_state,
        mode=StartMode.RESET_STACK,
        show_mode=ShowMode.EDIT,
        data={
            "employees": employees_list,
            "ticket_employees": ticket_employees,
        }
    )


def setup() -> Router:
    router = Router()

    # router.callback_query.register(set_ticket_operator_handler, SetTicketOperator.filter())
    router.message.register(set_ticket_operator_handler, Command(EDIT_TICKET_EMPLOYEE_COMMAND)) # SetTicketOperator.filter())

    return router