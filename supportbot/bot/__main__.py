import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from supportbot.bot.config import settings
from supportbot.bot.handlers import get_routers
from supportbot.bot.dialogs import get_dialogs
from supportbot.bot.middlewares import MessageLog

from aiogram_dialog import setup_dialogs


async def main():
    dp = Dispatcher()
    dp.include_routers(*get_routers(), *get_dialogs())
    dp.message.outer_middleware(MessageLog())  # log all messages from all users
    setup_dialogs(dp)
    bot = Bot(
        token=settings.bot.token.get_secret_value(),
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())