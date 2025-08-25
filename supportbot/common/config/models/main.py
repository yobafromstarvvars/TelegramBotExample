from dataclasses import dataclass
from pathlib import Path

from .paths import Paths

from supportbot.infrastructure.db.config.models.main import DBConfig
from supportbot.infrastructure.ssh.config.models.main import SSHConfig
from supportbot.infrastructure.redis.config.models.main import RedisConfig


@dataclass
class AppConfig:
    name: str


@dataclass
class Config:
    app: AppConfig
    paths: Paths
    db: DBConfig
    ssh: SSHConfig
    redis: RedisConfig


    @property
    def log_path(self) -> Path:
        return self.paths.log_path

    @property
    def config_path(self) -> Path:
        return self.paths.config_path

    @property
    def app_dir(self) -> Path:
        return self.paths.app_dir





