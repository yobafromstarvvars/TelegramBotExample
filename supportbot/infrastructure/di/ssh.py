from typing import AsyncIterable

from dishka import Provider, provide, Scope

from supportbot.infrastructure.ssh.config.models.main import SSHConfig, SSHConnectionConfig
from supportbot.infrastructure.ssh.factory import create_sshtunnel
from supportbot.infrastructure.db.config.models.main import DBConfig, MainDBConfig


from supportbot.infrastructure.db.factory import create_engine, create_session_maker
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker
from supportbot.infrastructure.db.dao.holder import HolderDao

import asyncssh

from asyncssh import connect, SSHClientConnection, SSHListener



class SSHTunnelProvider(Provider):
    scope = Scope.APP


    @provide
    async def get_listener(
        self,
        conn: SSHClientConnection,
        db_config: DBConfig
    ) -> AsyncIterable[SSHListener]:
        # TODO: how to serve ssh tunnel of a particular db connection, and also not create both ssh_connections at the same time, because it's not necessary
        listener = await conn.forward_local_port(
            "",
            db_config.main.ssh_tunnel.local_port,
            db_config.main.host,
            db_config.main.port
        )
        yield listener
        listener.close()
        # await listener.wait_closed()
    #
    #
    # @provide
    # async def get_main_listener(
    #     self,
    #     conn: SSHClientConnection,
    #     db_config: MainDBConfig
    # ) -> AsyncIterable[SSHListener]:
    #     listener = await conn.forward_local_port(
    #         "",
    #         db_config.ssh_tunnel.local_port,
    #         db_config.host,
    #         db_config.port
    #     )
    #     yield listener
    #     listener.close()
    #     # await listener.wait_closed()



    @provide
    async def get_sshtunnel(
        self,
        ssh_config: SSHConfig
    ) -> AsyncIterable[SSHClientConnection]:
        conn = await create_sshtunnel(ssh_config.main)
        yield conn
        conn.close()
        # await conn.wait_closed()



