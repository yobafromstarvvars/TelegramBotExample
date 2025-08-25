from dishka import Provider, provide, Scope, from_context
from dishka.integrations.aiogram import AiogramMiddlewareData

from aiogram.types import TelegramObject, Message

from supportbot.bot.services.identity import TgBotIdentityProvider


class BotIdpProvider(Provider):
    scope = Scope.REQUEST
    event = from_context(TelegramObject)
    aiogram_data = from_context(AiogramMiddlewareData)
    bot_idp = provide(TgBotIdentityProvider)