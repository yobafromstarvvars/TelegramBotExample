import json

from supportbot.common.config.models.paths import Paths


def read_config(paths: Paths) -> dict:
    with open(paths.config_file) as f_in:
        config = json.load(f_in)
    return config