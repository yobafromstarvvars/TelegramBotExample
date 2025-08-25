from dishka import Provider, provide, from_context, Scope
from supportbot.bot.services.forum import ForumHandler
from dishka.integrations.aiogram import AiogramMiddlewareData
from aiogram.types import TelegramObject


class ForumHandlerProvider(Provider):
    scope = Scope.REQUEST
    message = from_context(TelegramObject)
    aiogram_data = from_context(AiogramMiddlewareData)
    forum_handler = provide(ForumHandler)