from typing import Dict, List
from supportbot.infrastructure.db.config.models import DBConfig, RedisConfig
from supportbot.infrastructure.ssh.config.models.main import SSHConfig

from adaptix import Retort


def load_db_config(
    db_dict: Dict,
    dcf: Retort,
    ssh_config: SSHConfig | None = None
) -> DBConfig:
    # TODO: change this logic with loading dataclasses with adaptix
    # incorrect: using for loop to replace ssh conn name with the connation details that were loaded,
    # but we convert it to dict so that it can be loaded again
    # correct: ???
    for db_conn_config in db_dict.values():
        db_conn_config["ssh_tunnel"] = getattr(ssh_config, db_conn_config["ssh_tunnel"]).__dict__  # fixme: wrong implementation

    return dcf.load(db_dict, DBConfig)


def load_redis_config(redis_dict: dict, dcf: Retort) -> RedisConfig:
    return dcf.load(redis_dict, RedisConfig)