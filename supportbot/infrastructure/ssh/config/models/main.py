from dataclasses import dataclass
from abc import ABC



@dataclass
class SSHConnectionConfig(ABC):
    host: str
    port: int
    username: str
    password: str
    allow_agent: bool = False
    known_hosts: str | None = None
    local_port: int = 0


@dataclass
class MainSSHConnectionConfig(SSHConnectionConfig):
    pass



@dataclass
class SSHConfig:
    main: MainSSHConnectionConfig