from dataclasses import dataclass

from supportbot.common.config.models.main import Config
from supportbot.webhook.config.models.auth import AuthConfig
from .auth import AuthConfig


@dataclass
class WebhookConfig(Config):
    auth: AuthConfig
    context_path: str

    @classmethod
    def from_base(
            cls,
            base: Config,
            auth: AuthConfig,
            context_path: str
    ):
        return cls(
            auth=auth,
            context_path=context_path,
            **base.__dict__
        )