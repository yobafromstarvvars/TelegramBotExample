from aiogram.fsm.state import StatesGroup, State

class SetTicketOperatorSG(StatesGroup):
    """
    When messages are forwarded to the admin
    """
    list_current_operators = State()
    confirm_delete_ticket_operator = State()
    add_operators = State()
    confirm_add_ticket_operator = State()
    ask_send_history = State()  # send msg history: yes / no
    wait_send_history = State()  # user should forward all messages that he want to send to the assigned employee
    prompt_note = State()  # user should send text

    # searching_employee = State()
    # choosing_employee_search = State()
