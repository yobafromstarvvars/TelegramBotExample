from dataclasses import dataclass, field
from typing import Optional
from aiogram import types as tg_types




@dataclass
class Topic:
    name: str
    forum: Optional["Forum"] = None
    topic_type: Optional["TopicType"] = None
    db_id: int | None = None
    tg_id: int | None = None,
    icon_color: int | None = None
    ticket: Optional["Ticket"] = field(default=None)
    icon_emoji_id: int | None = None

    @classmethod
    def from_aiogram(cls, tg_topic: tg_types.ForumTopic) -> "Topic":
        return cls(
            tg_id=tg_topic.message_thread_id,
            name=tg_topic.name,
            icon_color=tg_topic.icon_color,
            icon_emoji_id=tg_topic.icon_custom_emoji_id
        )

    def with_data(
        self,
        ticket: Optional["Ticket"] = None,
        forum: Optional["Forum"] = None
    ) -> "Topic":
        self.ticket = ticket or self.ticket
        self.forum = forum or self.forum
        return self

