import operator

from aiogram.types import ContentType
from aiogram_dialog import Dialog, Window
from aiogram_dialog.widgets.text import Format, Const
from aiogram_dialog.widgets.input import (
    TextInput,
    MessageInput
)
from aiogram_dialog.widgets.kbd import (
    Button,
    Select,
    Row,
    Column,
    ScrollingGroup,
    Cancel,
    SwitchTo,

)

from supportbot.bot.states import SetTicketOperatorSG
from supportbot.bot.dialogs.set_ticket_operator.getter import (
    get_employees,
    get_ticket_employees,
    get_selected_new_ticket_employee,
    get_message_history
)
from supportbot.bot.dialogs.set_ticket_operator.handlers import (
    discard_message,

    on_del_employee_selected,
    on_del_employee_confirmed,
    on_add_employee_selected,

    set_ticket_history,
    message_history_received,

    skip_prompt_note_clicked,
    correct_prompt_note_received,
    incorrect_prompt_note_received,
    message_history_aborted
)




def history_input_check(text: str) -> str:
    return text



set_ticket_operator_dialog = Dialog(
    # Window(
    #     Format("Новый тикет!\n@{ticket_sender_name}\n\n{ticket_text}"),
    #     Row(
    #         Button(
    #             text=Const("Назначить"),
    #             id="set_employee_btn",
    #             on_click=choose_employee_btn_clicked
    #         ),
    #         # Button(
    #         #     text=Const("Взять на себя"),
    #         #     id="set_employee_btn",
    #         #     on_click=choose_employee_btn_clicked
    #         # ),
    #     ),
    #     state=SetTicketOperatorSG.searching_employee,
    #     getter=get_ticket_text
    # ),

    Window(
        # List all ticket employees

        Format("Текущие сотрудники (нажмите, чтобы удалить): "),
        MessageInput(
            func=discard_message,
            content_types=ContentType.ANY,
        ),
        Select(
            Format("{item.fullname}"),
            id="ticket_employee_list",
            item_id_getter=lambda employee: employee.db_id,
            items="ticket_employees",
            on_click=on_del_employee_selected,
        ),
        # Column(
        #     Select(
        #         Format("{item['name']}"),
        #         id="employee_list",
        #         item_id_getter=lambda x: x["telegram_bot_user"]["id"],
        #         items="employees",
        #         on_click=on_employee_selected,
        #     ),
        # ),
        Row(
    Cancel(Const("Отмена")),
            SwitchTo(Const("Добавить"), id="add_ticket_employee", state=SetTicketOperatorSG.add_operators),
        ),
        getter=get_ticket_employees,
        state=SetTicketOperatorSG.list_current_operators,
    ),

    Window(
        # Delete employee from ticket

        Format("Удалить сотрудника 'item.fullname' из тикета?"),
        MessageInput(
            func=discard_message,
            content_types=ContentType.ANY,
        ),
        Row(
            SwitchTo(Const("Назад"), id="go_back_btn", state=SetTicketOperatorSG.list_current_operators),
            Button(Const("Удалить"), id="confirm_delete_ticket_employee_btn", on_click=on_del_employee_confirmed),
        ),
        state=SetTicketOperatorSG.confirm_delete_ticket_operator
    ),

    Window(
        # Add a new employee to a ticket

        Format("Назначить сотрудника (всего: {total_count}): "),
        MessageInput(
            func=discard_message,
            content_types=ContentType.ANY,
        ),
        ScrollingGroup(
            Select(
                Format("{item[1].display_name}"),
                id="employee_select",
                item_id_getter=operator.itemgetter(0),
                items="employees",
                on_click=on_add_employee_selected,
            ),
            id="employees_scrolling_group",
            width=1,
            height=7
        ),
        # Select(
        #     Format("{item[1]}"),
        #     id="employees_select",
        #     item_id_getter=lambda e: e[0],
        #     items="employees",
        #     on_click=on_employee_selected,
        # ),
        # Column(
        #     Select(
        #         Format("{item['name']}"),
        #         id="employee_list",
        #         item_id_getter=lambda x: x["telegram_bot_user"]["id"],
        #         items="employees",
        #         on_click=on_employee_selected,
        #     ),
        # ),
        Row(
            SwitchTo(
                Const("Назад"),
                id="go_back_btn",
                state=SetTicketOperatorSG.list_current_operators,
                when="ticket_employees"  # display only if there are ticket_employees
            ),
            Cancel(Const("Отмена")),
        ),
        getter=get_employees,
        state=SetTicketOperatorSG.add_operators
    ),

    Window(
        Format("Добавить сотрудника \"{selected_employee.display_name}\" в тикет?"),
        MessageInput(
            func=discard_message,
            content_types=ContentType.ANY,
        ),
        Row(
            SwitchTo(Const("Назад"), id="go_back_btn", state=SetTicketOperatorSG.add_operators),
            SwitchTo(Const("Добавить"), id="confirm_add_ticket_employee_btn", state=SetTicketOperatorSG.ask_send_history),
        ),
        getter=get_selected_new_ticket_employee,
        state=SetTicketOperatorSG.confirm_add_ticket_operator
    ),

    Window(
        Format("Хотите отправить историю сообщений тикета сотруднику?"),
        MessageInput(
            func=discard_message,
            content_types=ContentType.ANY,
        ),
        Row(
            Button(
                Const("Да"),
                id="show_history_yes_btn",
                on_click=set_ticket_history
            ),
            Button(
                Const("Нет"),
                id="show_history_no_btn",
                on_click=set_ticket_history
            ),
        ),
        Row(
            SwitchTo(
                Const("Выбрать, что отправить"),
                id="show_history_choose_btn",
                state=SetTicketOperatorSG.wait_send_history
            ),
        ),
        SwitchTo(
            Const("Назад"),
            id="go_back_btn",
            state=SetTicketOperatorSG.add_operators
        ),
        state=SetTicketOperatorSG.ask_send_history
    ),

    Window(
        Format("Выберите и перешлите сюда сообщения, которые хотите отправить"),
        MessageInput(
            func=message_history_received,
            content_types=ContentType.ANY,
        ),
        Row(
            Button(
                Const("Назад"),
                id="go_back_btn",
                on_click=message_history_aborted
            ),
            SwitchTo(
                Const("Пропустить"),
                id="skip_send_history_btn",
                state=SetTicketOperatorSG.prompt_note,
            ),
            when="show_row"
        ),
        Column(
            SwitchTo(
                Const("Все сообщения пересланы"),
                id="send_history_done_btn",
                state=SetTicketOperatorSG.prompt_note,
            ),
            Button(
                Const("Назад"),
                id="go_back_btn",
                on_click=message_history_aborted
            ),
            when="show_column"
        ),
        getter=get_message_history,
        state=SetTicketOperatorSG.wait_send_history
    ),

    Window(
        # Prompt for an additional note

        Format("Введите дополнительный комментарий (он будет отправлен сотруднику)"),
        Button(
            Const("Пропустить и назначить"),
            id="skip_prompt_note_btn",
            on_click=skip_prompt_note_clicked
        ),
        SwitchTo(Const("Назад"), id="go_back_btn", state=SetTicketOperatorSG.ask_send_history),
        MessageInput(
            func=correct_prompt_note_received,
            content_types=ContentType.ANY,
        ),
        state=SetTicketOperatorSG.prompt_note
    )
)

