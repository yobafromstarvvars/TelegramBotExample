import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from supportbot.api import ApiClient

from aiogram_dialog import BgManagerFactory
from typing import Any, Callable, Awaitable
from supportbot.infrastructure.db.dao.holder import HolderDao
from aiogram.types import TelegramObject, Message
from aiogram.fsm.context import FSMContext
from supportbot.bot.utils.data import BotMiddlewareData

from aiogram import BaseMiddleware




logger = logging.getLogger(LoggerNames.MIDDLEWARE)


class SetTicketOperatorMiddleware(BaseMiddleware):

    async def __call__(  # type: ignore[override]
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: BotMiddlewareData
    ) -> Any:
        logger.debug("Entering '%s'" % self.__class__.__name__)

        return await handler(event, data)
