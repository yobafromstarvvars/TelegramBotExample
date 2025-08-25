from aiogram import types as tg_types
import enum

from dataclasses import dataclass



class ChatType(enum.StrEnum):
    CHANNEL = "channel"
    PRIVATE = "private"
    GROUP = "group"
    SUPERGROUP = "supergroup"



@dataclass
class Chat:
    tg_id: int
    type: str
    topic_tg_id: int | None = None

    @property
    def is_private(self):
        return self.type == ChatType.PRIVATE

    @property
    def is_supergroup(self):
        return self.type == ChatType.SUPERGROUP

    @classmethod
    def from_aiogram(cls, tg_chat: tg_types.Chat) -> "Chat":
        return cls(
            tg_id=tg_chat.id,
            type=tg_chat.type,
        )





