from dishka import Provider, Scope, provide
from typing import AsyncIterable

from supportbot.bot.config.parser.main import load_config as load_bot_config
from supportbot.bot.config.models.main import BotConfig

from supportbot.common.config.models.main import Config
from supportbot.common.config.parser.main import load_config

from supportbot.common.config.models.paths import Paths
from supportbot.common.config.parser.paths import common_get_paths

from supportbot.infrastructure.db.config.models.main import DBConfig
from supportbot.infrastructure.ssh.config.models.main import SSHConfig



class ConfigProvider(Provider):
    scope = Scope.APP

    def __init__(self, path_env: str = "PPPPPPPPP"):
        super().__init__()
        self.path_env = path_env

    @provide
    def get_paths(self) -> Paths:
        return common_get_paths(self.path_env)

    @provide
    def get_bot_config(self, paths: Paths) -> BotConfig:
        return load_bot_config(paths)

    @provide
    def get_base_config(self, bot_config: BotConfig) -> Config:
        # We don't use base config anywhere, but for constructing other configs
        # Use bot config as the base
        return bot_config



class DbConfigProvider(Provider):
    scope = Scope.APP

    @provide
    def get_db_config(self, config: Config) -> DBConfig:
        return config.db



class SSHConfigProvider(Provider):
    scope = Scope.APP

    @provide
    def get_ssh_config(self, config: Config) -> SSHConfig:
        return config.ssh

