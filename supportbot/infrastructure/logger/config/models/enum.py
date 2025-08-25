from enum import StrEnum


class LoggerNames(StrEnum):
    # Infrastructure
    DATABASE = "db"
    API = "api"
    REDIS = "redis"
    CONFIG = "config"
    # Core
    UTILS = "utils"
    CORE = "core"
    CORE_SERVICES = "core_services"
    MIDDLEWARE = "middleware"
    # Bot
    BOT_SERVICES = "bot_services"
    BOT = "bot"
    HANDLERS = "handlers"
    DIALOG = "aiogram_dialog"





