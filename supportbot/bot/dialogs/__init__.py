from aiogram import Router, Dispatcher
from aiogram_dialog import setup_dialogs

from supportbot.bot.dialogs import (
    set_ticket_operator
)

from aiogram_dialog.api.protocols import BgManagerFactory
from supportbot.bot.dialogs.set_ticket_operator.dialogs import set_ticket_operator_dialog


def setup(dp: Dispatcher) -> BgManagerFactory:
    """
    Returns dialogs in the correct order (upper - more important)
    :return:
    """
    dialogs_router = Router(name="dialogs")

    dialogs_router.include_router(set_ticket_operator.setup())

    bg_manager = setup_dialogs(dialogs_router)
    dp.include_router(dialogs_router)
    return bg_manager