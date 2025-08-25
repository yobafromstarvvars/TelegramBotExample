from dishka import Provider, provide, from_context, Scope
from supportbot.bot.services.message import MessageHandler
from dishka.integrations.aiogram import AiogramMiddlewareData
from aiogram.types import TelegramObject


class MessageHandlerProvider(Provider):
    scope = Scope.REQUEST
    message = from_context(TelegramObject)
    aiogram_data = from_context(AiogramMiddlewareData)
    message_handler = provide(MessageHandler)