import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List, Dict

from aiogram_dialog import DialogManager
from aiogram_dialog.widgets.kbd import Button
from aiogram_dialog.widgets.text import Const

from supportbot.core.models import dto
from supportbot.core.services.user import get_designers

from supportbot.infrastructure.db.dao.holder import HolderDao



logger = logging.getLogger(LoggerNames.DIALOG)




async def get_employees(
    dialog_manager: DialogManager,
    dao: HolderDao,
    user: dto.User,
    **kwargs
):
    """ Get all employees from DB """
    employees_list = dialog_manager.start_data["employees"]
    logger.debug("Employees getter. employees_list: %s" % employees_list)

    # Abort selecting if there are no employees
    dialog_manager.dialog_data["employees_on_page"] = employees_list
    data = {
        "employees": employees_list.items(),
        "total_count": len(employees_list)
    }

    return data


async def get_selected_new_ticket_employee(dialog_manager: DialogManager, **kwargs) -> Dict:
    employee = dialog_manager.dialog_data.get("new_ticket_employee")
    assert employee is not None, ("Employee not found in dialog_data"
                                       " after clicking on the button")
    logger.debug("Window getter. Get employee: %s" % employee)
    return {
        "selected_employee": employee
    }



async def get_ticket_employees(**kwargs):
    ticket_employees = kwargs["aiogd_context"].start_data.get("ticket_employees")
    assert ticket_employees is not None, "'ticket_employees' should be passed at the start of the dialog"
    return {
        "ticket_employees": ticket_employees
    }


async def get_message_history(dialog_manager: DialogManager, **kwargs):
    ticket_history = dialog_manager.dialog_data.get("ticket_history", [])
    return {
        "ticket_history": ticket_history,
        "show_row": not bool(ticket_history),
        "show_column": bool(ticket_history),
    }