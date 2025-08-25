from supportbot.webhook.config.models.main import WebhookConfig
from supportbot.webhook.config.parser.auth import load_config as load_auth

from supportbot.common.config.models.paths import Paths

from supportbot.common.config.parser.config_file_reader import read_config
from supportbot.common.config.parser.main import load_config as load_common_config

from adaptix import Retort


def load_config(paths: Paths) -> WebhookConfig:
    dcf = Retort()
    config_dct = read_config(paths)

    return WebhookConfig.from_base(
        base=load_common_config(config_dct, paths, dcf),
        auth=load_auth(config_dct["api"]["auth"], dcf),
        context_path=config_dct["api"]["context_path"]
    )