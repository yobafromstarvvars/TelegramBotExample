import logging

from aiogram_dialog import BgManagerFactory
from typing import Any, Callable, Awaitable
from supportbot.infrastructure.db.dao.holder import HolderDao
from aiogram.types import TelegramObject
from supportbot.bot.utils.data import BotMiddlewareData

from aiogram import BaseMiddleware

from supportbot.bot.config.models.main import BotConfig

from sqlalchemy import text

from supportbot.infrastructure.logger.config.models.enum import LoggerNames
from aiogram.enums import UpdateType
from supportbot.bot.services.identity import TgBotIdentityProvider


from supportbot.bot.services.identity import save_user
logger = logging.getLogger(LoggerNames.MIDDLEWARE)


class DataLoadMiddleware(BaseMiddleware):

    async def __call__(  # type: ignore[override]
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: BotMiddlewareData,
    ) -> Any:
        logger.debug("Entering '%s'" % self.__class__.__name__)


        dishka = data["dishka_container"]

        identity_provider = await dishka.get(TgBotIdentityProvider)
        dao = await dishka.get(HolderDao)

        data["chat"] = await identity_provider.get_chat()
        data["topic"] = await identity_provider.get_topic()
        # todo: remake this shit
        data["ticket"] = await dao.ticket.get_by_topic_tg_id(data["chat"].topic_tg_id)
        logger.debug(f"{data['ticket']=}")
        data["user"] = await identity_provider.get_user()
        logger.debug("User loaded: %s" % data["user"])

        return await handler(event, data)
