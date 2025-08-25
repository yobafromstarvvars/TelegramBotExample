# Logging all updates



from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from typing import Any
from aiogram.dispatcher.middlewares.data import MiddlewareData



class LoggingMiddleware(BaseMiddleware):

    def __init__(self):
        pass


    async def __call__(
        self,
        handler,
        event: TelegramObject,
        data: MiddlewareData
    ) -> Any:
        print("Logging middleware")
        result = ''
        # result = await handler()
        return result
