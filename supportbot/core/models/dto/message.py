# todo: this file should contain dto but I didn't learn what it is yet :)
import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from dataclasses import dataclass, field
from aiogram import types as tg_types
from typing import List, Optional
import datetime as dt

from .user import User
from .ticket import Ticket
from .access_level import AccessLevel
from .message_type import MessageType
from .chat import Chat

# from supportbot.bot.utils.update import CommandHandler


logger = logging.getLogger(LoggerNames.CORE)




@dataclass
class MessageProperties:
    text: str | None = None




@dataclass(kw_only=True)
class TgMessage(MessageProperties):
    id: int
    tg_created_at: dt.datetime
    chat: Chat
    tg_updated_at: dt.datetime | None = None
    reply_to_tg_message: Optional["TgMessage"] = None
    topic_tg_id: int | None = None
    topic: Optional["Topic"] = None
    message: Optional["Message"] = None


    @property
    def is_command(self):
        return self.text.startswith("/")

    @classmethod
    def from_aiogram(cls, tg_msg: tg_types.Message):
        reply_to_tg_message = (
            cls.from_aiogram(tg_msg.reply_to_message)
            if tg_msg.reply_to_message is not None
            else None
        )

        return cls(
            id=tg_msg.message_id,
            reply_to_tg_message=reply_to_tg_message,
            tg_created_at=tg_msg.date,
            tg_updated_at=tg_msg.edit_date,
            text=tg_msg.html_text,
            chat=Chat.from_aiogram(tg_msg.chat),
            topic_tg_id=tg_msg.message_thread_id
        )

    def with_data(self, topic: Optional["Topic"] = None):
        self.topic = topic or self.topic
        return self


    def to_full_message(self, sender: User) -> "Message":
        return Message(
            updated_at=self.tg_updated_at,
            created_at=self.tg_created_at,
            sender=sender,
            text=self.text,
            tg_messages=[self]
        )



@dataclass(kw_only=True)
class Message(MessageProperties):
    created_at: dt.datetime
    sender: User
    id: int | None = None
    type: MessageType | None = field(default=None)
    access_level: AccessLevel | None = field(default=None)
    updated_at: dt.datetime | None = field(default=None)
    reply_to_message: Optional["Message"] = field(default=None)
    ticket: Ticket | None = field(default=None)
    # is_command: bool = False
    tg_messages: List["TgMessage"] = field(default_factory=list)

    @property
    def is_command(self):
        return self.text.startswith("/")

    @property
    def topic(self) -> Optional["Topic"]:
        if self.tg_messages:
            return self.tg_messages[0].topic
        return None

    @property
    def topic_tg_id(self) -> int | None:
        if self.tg_messages:
            return self.tg_messages[0].topic_tg_id
        return None

    @property
    def tg_message(self) -> Optional["TgMessage"]:
        if self.tg_messages and len(self.tg_messages) == 1:
            return self.tg_messages[0]
        return None


