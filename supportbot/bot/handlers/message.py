#
# Ticket operations such as set operator
#
import logging
import re

from supportbot.infrastructure.logger import LoggerNames

from aiogram.types import CallbackQuery, Message
from aiogram import Router, Bot
from aiogram.filters.command import Command

from supportbot.infrastructure.db.dao.holder import HolderDao
from supportbot.core.models import dto

from dishka import FromDishka
from dishka.integrations.aiogram import inject

from supportbot.bot.services.message import MessageHandler
from supportbot.core.utils.exceptions import TicketError, TooManyTicketsError, TicketNotFound




logger = logging.getLogger(LoggerNames.HANDLERS)



async def discard_command(message: Message):
    await message.answer("Команда не найдена")




@inject
async def process_message(
    message: Message,
    # loaded_message: dto.Message,
    user: dto.User,
    message_handler: FromDishka[MessageHandler],
):
    """ An update is a message that should be sent somewhere forward """

    try:
        if not user.is_bot:
            loaded_message = await message_handler.get_message()
            if not loaded_message.is_command:
                await message_handler.send_message(loaded_message)  # with tg_messages filled
    except TicketNotFound as e:
        # TODO: handle exception: employee doesn't have a ticket which should be possible
        logging.info(
            "Ticket not found. Employee shouldn't have an way to send message to a topic with a closed ticket probably !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        pass
    except AssertionError as e:
        logging.error("Missing data", exc_info=e)




def setup() -> Router:
    router = Router()

    router.message.register(discard_command, Command(re.compile(r".+")))
    router.message.register(process_message)

    return router