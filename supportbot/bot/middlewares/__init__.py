from aiogram import Dispatcher
from aiogram_dialog import BgManagerFactory


from .router_middleware import RouterMiddleware
from .logging_middleware import LoggingMiddleware
from .init_middleware import InitMiddleware
from .message_handler_middleware import MessageHandlerMiddleware
from .data_load_middleware import DataLoadMiddleware




def setup(
    dp: Dispatcher,
    bg_manager_factory: BgManagerFactory
) -> None:
    # dp.message.middleware(LoggingMiddleware())

    # Order of the middlewares is crucial
    dp.update.outer_middleware(InitMiddleware(bg_manager_factory))
    dp.update.outer_middleware(DataLoadMiddleware())
    # dp.message.middleware(MessageHandlerMiddleware())
    # dp.message.middleware(RouterMiddleware())

