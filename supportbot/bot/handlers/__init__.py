import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from aiogram import Dispatcher
from aiogram_dialog.api.protocols import BgManagerFactory

from supportbot.bot.dialogs import setup as setup_dialogs
from supportbot.bot.handlers import ticket, admin, base, dev, message

logger = logging.getLogger(LoggerNames.CONFIG)


def setup(dp: Dispatcher) -> BgManagerFactory:
    bg_manager = setup_dialogs(dp)

    dp.include_router(ticket.setup())
    dp.include_router(admin.setup())
    dp.include_router(base.setup())
    dp.include_router(dev.setup())
    dp.include_router(message.setup())



    logger.debug("Handlers configured successfully")
    return bg_manager




