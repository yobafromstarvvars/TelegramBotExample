from dishka import Provider
from typing import List

from supportbot.infrastructure.di.bot import BotProvider
from supportbot.infrastructure.di.db import DBProvider, DAOProvider
from supportbot.infrastructure.di.ssh import SSHTunnelProvider
from supportbot.infrastructure.di.config import (
    ConfigProvider,
    DbConfigProvider,
    SSHConfigProvider
)


def get_providers(path_env: str) -> List[Provider]:
    return [
        # Config
        ConfigProvider(path_env),
        DbConfigProvider(),
        SSHConfigProvider(),

        BotProvider(),
        DBProvider(),
        SSHTunnelProvider(),
        DAOProvider(),
    ]