from aiogram import Dispatcher
from dishka import Provider, Scope, provide, AsyncContainer
from supportbot.bot.middlewares import setup as setup_middlewares
from supportbot.bot.handlers import setup as setup_handlers
# from aiogram.fsm.storage.memory import MemoryStorage
from dishka.integrations.aiogram import setup_dishka







class DpProvider(Provider):
    scope = Scope.APP

    @provide
    def create_dispatcher(
            self,
            dishka: AsyncContainer
    ) -> Dispatcher:
        dp = Dispatcher()

        # TODO: we add dishka container to the aiogram middleware data
        setup_dishka(
            container=dishka,
            router=dp
        )
        bg_manager_factory = setup_handlers(dp)
        setup_middlewares(
            dp=dp,
            bg_manager_factory=bg_manager_factory
        )

        return dp

