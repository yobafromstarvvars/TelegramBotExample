from aiogram_dialog import DialogManager, BgManagerFactory
from supportbot.bot.config.models.main import BotConfig
from supportbot.core.models import dto
from supportbot.bot.enums import SupportBotUpdateType
from dishka import AsyncContainer
from supportbot.infrastructure.db.dao.holder import HolderDao


from aiogram.dispatcher.middlewares.data import MiddlewareData



class DialogMiddlewareData(MiddlewareData):
    dialog_manager: DialogManager
    # TODO: this was also specified in shvatka
    # aiogd_storage_proxy: StorageProxy
    # aiogd_stack: Stack
    # aiogd_context: Context




class BotMiddlewareData(DialogMiddlewareData):
    config: BotConfig
    bg_manager_factory: BgManagerFactory
    dao: HolderDao
    bot_update_type: SupportBotUpdateType
    dishka_container: AsyncContainer
    user: dto.User
    chat: dto.Chat
    loaded_message: dto.Message
    topic: dto.Topic | None
    forum: dto.Forum | None
    ticket: dto.Ticket | None



