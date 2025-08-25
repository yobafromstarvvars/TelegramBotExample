import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import Any, Callable, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message

from supportbot.bot.utils.data import BotMiddlewareData
from supportbot.bot.services.message import MessageHandler
from supportbot.core.utils.exceptions import TicketNotFound



logger = logging.getLogger(LoggerNames.MIDDLEWARE)


class MessageHandlerMiddleware(BaseMiddleware):

    async def __call__(  # type: ignore[override]
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: BotMiddlewareData
    ) -> Any:
        logger.debug("Entering '%s'" % self.__class__.__name__)

        dishka = data["dishka_container"]
        message_handler = await dishka.get(MessageHandler)

        chat = data["chat"]


        try:
            data["ticket"] = data["ticket"] or await message_handler.get_ticket()
        except TicketNotFound as e:
            # TODO: handle exception: employee doesn't have a ticket which should be possible
            logging.info("Ticket not found. Employee shouldn't have an way to send message to a topic with a closed ticket probably !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            pass
        except AssertionError as e:
            logging.error("Missing data", exc_info=e)
        else:
            return await handler(event, data)

        return None
