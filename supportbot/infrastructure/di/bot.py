from dishka import provide, Provider, Scope
from supportbot.bot.config.models.main import BotConfig
from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from typing import AsyncIterable


class BotProvider(Provider):
    scope = Scope.APP

    @provide
    async def get_bot(self, bot_config: BotConfig) -> AsyncIterable[Bot]:
        async with Bot(
            token=bot_config.bot.token,
            default=DefaultBotProperties(
                parse_mode=ParseMode.HTML
            )
        ) as bot:
            # TODO: setup jinja2 before yielding
            yield bot




