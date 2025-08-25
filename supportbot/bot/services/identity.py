import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import TypedDict, cast
from aiogram.types import TelegramObject

from dishka.integrations.aiogram import AiogramMiddlewareData

from supportbot.core.services.user import upsert_user, get_full_user
from supportbot.core.services.topic import get_topic_by_tg_id
from supportbot.core.models import dto
from supportbot.core.utils.exceptions import InvalidChatType

from supportbot.bot.utils.data import BotMiddlewareData
from supportbot.infrastructure.db.dao.holder import HolderDao




logger = logging.getLogger(LoggerNames.BOT_SERVICES)




class LoadedData(TypedDict, total=False):
    user: dto.User | None
    chat: dto.Chat | None
    topic: dto.Topic | None




class TgBotIdentityProvider:
    def __init__(
        self,
        *,
        dao: HolderDao,
        event: TelegramObject,
        aiogram_data: AiogramMiddlewareData
    ) -> None:
        self.dao = dao
        self.event = event
        self.aiogram_data = aiogram_data
        self.cache = LoadedData()


    async def get_user(self) -> dto.User:
        data = cast(BotMiddlewareData, self.aiogram_data)
        if "user" in self.cache:
            return self.cache["user"]

        user = await save_user(data, self.dao)
        logger.debug(f"{user=}")

        self.cache["user"] = await get_full_user(
            user,
            await self.get_chat(),
            self.dao.user_upserter
        )
        return self.cache["user"]


    async def get_chat(self) -> dto.Chat:
        data = cast(BotMiddlewareData, self.aiogram_data)
        if "chat" in self.cache:
            return self.cache["chat"]

        self.cache["chat"] = await save_chat(data, self.dao)

        if not self.cache["chat"].is_private and not self.cache["chat"].is_supergroup and self.cache["chat"].type:
            logger.error("Invalid chat type: %s" % self.cache["chat"])
            raise InvalidChatType

        return self.cache["chat"]


    async def get_topic(self) -> dto.Topic | None:
        data = cast(BotMiddlewareData, self.aiogram_data)
        if "topic" in self.cache:
            return self.cache["topic"]

        chat = data["chat"]
        self.cache["topic"] = await get_topic_by_tg_id(chat.topic_tg_id, self.dao.topic_upserter)
        return self.cache["topic"]




async def save_chat(
    data: BotMiddlewareData,
    dao: HolderDao
) -> dto.Chat | None:
    chat = data.get("event_chat", None)
    if not chat:
        return None

    saved_chat = dto.Chat.from_aiogram(chat)
    saved_chat.topic_tg_id = data.get("event_thread_id")

    # return await upsert_chat(dto.Chat.from_aiogram(chat), dao.chat_handler)
    return saved_chat



async def save_user(
    data: BotMiddlewareData,
    dao: HolderDao
) -> dto.User | None:
    user = data.get("event_from_user", None)
    if not user:
        return None

    # We use upsert instead of get_or_create so that we can update the user info
    # Otherwise if the user would change his info, we wouldn't know that
    return await upsert_user(
        data=dto.User.from_aiogram(user),
        bot=dto.BotDto(db_id=2),  # TODO: remove hardcoding. This information should be loaded at the start of the bot, when configuration is loaded
        dao=dao.user_upserter
    )




