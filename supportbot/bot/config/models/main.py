# TODO: why do we need pydantic at all if we can just use python type notation??
from pydantic import BaseModel, SecretStr

# TODO: why do we need dataclasses in models??
from dataclasses import dataclass
# TODO: why do we need bot configuration separately??
from supportbot.bot.config.models.bot import TgBotConfig, TgClientConfig
from supportbot.common.config.models.main import Config


@dataclass
class BotConfig(Config):
    bot: TgBotConfig
    client: TgClientConfig

    @classmethod
    def from_base(
            cls,
            base: Config,
            bot: TgBotConfig,
            client: TgClientConfig
    ):
        return cls(
            bot=bot,
            client=client,
            **base.__dict__
        )
