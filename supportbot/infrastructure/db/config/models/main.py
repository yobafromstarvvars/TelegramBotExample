import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import Protocol, Optional
from sqlalchemy.ext.asyncio import AsyncEngine
from supportbot.infrastructure.ssh.config.models.main import SSHConnectionConfig

from dataclasses import dataclass
from sqlalchemy import URL




logger = logging.getLogger(LoggerNames.CONFIG)




class IDBConfigProperties(Protocol):
    echo: bool

    @property
    def uri(self):
        raise NotImplementedError



@dataclass
class DBConfigProperties(IDBConfigProperties):
    type: str | None = None
    connector: str | None = None
    host: str | None = None
    port: int | None = None
    username: str | None = None
    password: str | None = None
    name: str | None = None
    ssh_tunnel: Optional["SSHConnectionConfig"] = None
    path: str | None = None  # sqlite filepath
    echo: bool = False

    @property
    def uri(self) -> URL | str:
        if self.type in ("mysql", "postgresql"):
            uri = URL.create(
                drivername=f"{self.type}+{self.connector}",
                username=self.username,
                password=self.password,
                host=self.host,
                port=self.port,
                database=self.name
            )
        elif self.type == "sqlite":
            uri = f"{self.type}://{self.path}"
        else:
            raise ValueError("DB_TYPE not mysql, sqlite or postgres")
        logger.debug(uri)
        return uri




@dataclass
class MainDBConfig(DBConfigProperties):
    pass


@dataclass
class PostServiceDBConfig(DBConfigProperties):
    pass


@dataclass
class DBConfig:
    main: MainDBConfig
    post_service: PostServiceDBConfig


@dataclass
class SAEngineHolder:
    main: AsyncEngine
    post_service: AsyncEngine














@dataclass
class RedisConfig:
    url: str
    port: int = 6379
    db: int = 1