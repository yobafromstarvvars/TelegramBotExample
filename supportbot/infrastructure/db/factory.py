from supportbot.infrastructure.db.config.models.main import (
    DBConfigProperties,
    SAEngineHolder
)
from .models import BaseTelegramBotModel, BasePostServiceModel

from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine, async_sessionmaker, AsyncSession

from asyncssh import SSHListener





def create_engine(
    db_config: DBConfigProperties,
    ssh_listener: SSHListener | None = None
) -> AsyncEngine:
    if ssh_listener is not None:
        db_config.port = ssh_listener.get_port()
    engine = create_async_engine(db_config.uri, echo=db_config.echo)
    return engine


def create_session_maker(
        engines: SAEngineHolder
) -> async_sessionmaker[AsyncSession]:
    pool: async_sessionmaker[AsyncSession] = async_sessionmaker(
        autoflush=False, expire_on_commit=False, binds={
            BasePostServiceModel: engines.post_service,
            BaseTelegramBotModel: engines.main,
        }
    )
    return pool
