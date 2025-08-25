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

from supportbot.bot.config.models.main import BotConfig

from sqlalchemy import text

from aiogram.enums import UpdateType
from supportbot.bot.enums import SupportBotUpdateType

from supportbot.bot.services.message import MessageHandler
from supportbot.core.models import dto
from supportbot.core.utils.exceptions import TicketError, TooManyTicketsError, TicketNotFound

from supportbot.bot.states import SetTicketOperatorSG






logger = logging.getLogger(LoggerNames.MIDDLEWARE)


class RouterMiddleware(BaseMiddleware):

    async def __call__(  # type: ignore[override]
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: BotMiddlewareData
    ) -> Any:
        logger.debug("Entering '%s'" % self.__class__.__name__)

        dishka = data["dishka_container"]
        message_handler = await dishka.get(MessageHandler)

        print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        state: FSMContext = data["state"]
        from supportbot.bot.states import SetTicketOperatorSG
        print(await state.get_state())
        print(SetTicketOperatorSG.add_operators)

        try:
            msg = data["loaded_message"]
            if not msg.is_command and not data["user"].is_bot:
                data["loaded_message"] = await message_handler.send_message(msg)  # with tg_messages filled
        except AssertionError as e:
            logging.error("Missing data", exc_info=e)
        else:
            return await handler(event, data)

        return None
