from dataclasses import dataclass


@dataclass
class TgBotConfig:
    token: str
    superusers = list[int]


@dataclass
class TgClientConfig:
    api_id: str
    api_hash: str
    device_model: str
    system_version: str
    app_version: str
    lang_code: str
    system_lang_code: str


