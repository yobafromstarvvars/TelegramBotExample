from supportbot.bot.config.models.main import BotConfig
from supportbot.bot.config.models.bot import TgBotConfig, TgClientConfig
from supportbot.common.config.models.paths import Paths
from supportbot.infrastructure.db.config.models.main import DBConfigProperties

from supportbot.common.config.parser.config_file_reader import read_config
from supportbot.common.config.parser.main import load_config as load_common_config
from supportbot.infrastructure.ssh.config.parser.main import load_config as load_ssh_config

from adaptix import Retort, loader, P, constructor, Chain, name_mapping





def load_config(paths: Paths) -> BotConfig:
    config_dct = read_config(paths)

    dcf = Retort()

    return BotConfig.from_base(
        base=load_common_config(config_dct, paths, dcf),
        bot=dcf.load(config_dct["bot"], TgBotConfig),
        client=dcf.load(config_dct["bot"]["client"], TgClientConfig),
    )
