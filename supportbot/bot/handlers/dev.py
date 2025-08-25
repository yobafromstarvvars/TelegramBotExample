#
# File with handlers that process simple commands and do not require a complex logic
#


from aiogram import Router, Bot
from aiogram.types import Message
from aiogram.filters.command import CommandStart, Command

from supportbot.bot.views.commands import CHAT_INFO_COMMAND




async def get_chat_info(message: Message):
    await message.answer(str(message.chat.__dict__))




def setup() -> Router:
    router = Router()

    router.message.register(get_chat_info, Command(CHAT_INFO_COMMAND))

    return router