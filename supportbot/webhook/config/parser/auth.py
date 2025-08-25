from adaptix import Retort
from supportbot.webhook.config.models.auth import AuthConfig


def load_config(config_dict: dict, dcf: Retort) -> AuthConfig:
    return dcf.load(config_dict, AuthConfig)