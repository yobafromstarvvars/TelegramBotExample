import typing

from supportbot.core.models import dto

from dataclasses import dataclass

if typing.TYPE_CHECKING:
    from supportbot.infrastructure.db.dao.holder import HolderDao




@dataclass
class ChatHandler:
    dao: "HolderDao"

    async def upsert_chat(self, chat: dto.Chat) -> dto.Chat:
        pass