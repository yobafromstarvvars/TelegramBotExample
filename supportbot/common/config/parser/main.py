from adaptix import Retort

from supportbot.common.config.models.main import Config, AppConfig, Paths
from supportbot.infrastructure.db.config.parser.main import load_db_config, load_redis_config
from supportbot.infrastructure.ssh.config.parser.main import load_config as load_ssh_config


def load_config(config_dct: dict, paths: Paths, dcf: Retort) -> Config:
    ssh_config = load_ssh_config(config_dct["ssh"], dcf)

    return Config(
        app=load_app_config(config_dct["app"], dcf),
        paths=paths,
        ssh=ssh_config,
        db=load_db_config(config_dct["db"], dcf, ssh_config),
        redis=load_redis_config(config_dct["redis"], dcf)
    )

def load_app_config(config_dct: dict, dcf: Retort) -> AppConfig:
    return dcf.load(config_dct, AppConfig)