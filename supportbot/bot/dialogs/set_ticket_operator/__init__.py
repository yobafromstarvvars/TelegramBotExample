from .dialogs import set_ticket_operator_dialog
from .middleware import SetTicketOperatorMiddleware
from aiogram import Router


def setup() -> Router:
    dialog_main_router = Router()

    # setup_middlewares(set_ticket_operator_dialog)
    dialog_main_router.include_router(set_ticket_operator_dialog)

    # dialog_main_router.message.outer_middleware(SetTicketOperatorMiddleware())

    return dialog_main_router