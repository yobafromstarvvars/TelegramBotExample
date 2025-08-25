from typing import AsyncIterable


from asyncssh import SSHListener

from dishka import Provider, provide, Scope

from supportbot.infrastructure.db.config.models.main import DBConfig, SAEngineHolder
from supportbot.infrastructure.db.factory import create_engine, create_session_maker
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker
from supportbot.infrastructure.db.dao.holder import HolderDao







class DBProvider(Provider):
    scope = Scope.APP

    # @provide
    # async def get_engine(
    #     self,
    #     db_config: DBConfig,
    #     ssh_listener: SSHListener
    # ) -> AsyncIterable[AsyncEngine]:
    #     engine = create_engine(db_config, ssh_listener)
    #     yield engine
    #     await engine.dispose(True)


    @provide
    async def get_engines(  # TODO: important to use static local port in ssh_tunnel in order to keep the provider in the app scope
        self,
        db_config: DBConfig,
        ssh_listener: SSHListener
    ) -> AsyncIterable[SAEngineHolder]:
        engines = SAEngineHolder(
            main=create_engine(db_config.main, ssh_listener),
            post_service=create_engine(db_config.post_service),
        )
        yield engines
        for engine in engines.__dict__.values():
            await engine.dispose(True)


    @provide
    async def get_pool(
        self,
        engines: SAEngineHolder,
    ) -> async_sessionmaker[AsyncSession]:
        return create_session_maker(engines)


    @provide(scope=Scope.REQUEST)
    async def get_session(
        self,
        pool: async_sessionmaker[AsyncSession],
    ) -> AsyncIterable[AsyncSession]:
        async with pool() as session:
            yield session




class DAOProvider(Provider):
    scope = Scope.REQUEST

    @provide
    async def get_dao(
        self,
        session: AsyncSession
    ) -> HolderDao:
        return HolderDao(
            session
        )





