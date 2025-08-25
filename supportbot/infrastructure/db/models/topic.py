from .base import BaseTelegramBotModel, intpk, created_at, updated_at, user_id, access_level_id

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String

from typing import List

from supportbot.core.models import dto


class TopicModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_topics"

    id: Mapped[intpk]
    telegram_id: Mapped[int] = mapped_column(unique=True)
    name: Mapped[str] = mapped_column(String(128))

    forum_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_forums.id", ondelete="NO ACTION", onupdate="CASCADE")
    )
    forum: Mapped["ForumModel"] = relationship()

    ticket_id: Mapped[int | None] = mapped_column(
        ForeignKey("telegram_bot_tickets.id", ondelete="NO ACTION", onupdate="CASCADE")
    )
    ticket: Mapped["TicketModel"] = relationship(
        back_populates="topics"
    )

    telegram_icon_color: Mapped[int]
    telegram_icon_emoji_id: Mapped[int | None]

    topic_type_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_topic_types.id", ondelete="NO ACTION", onupdate="CASCADE"),
        server_default="1"
    )
    topic_type: Mapped["TopicTypeModel"] = relationship()

    messages: Mapped[List["MessageModel"]] = relationship(
        secondary="telegram_bot_telegram_messages",
        back_populates="tg_messages"
    )

    def to_dto(
        self,
        forum: dto.Forum | None = None,
        ticket: dto.Ticket | None = None,
        topic_type: dto.TopicType | None = None
    ):
        return dto.Topic(
            db_id=self.id,
            tg_id=self.telegram_id,
            name=self.name,
            forum=forum,
            ticket=ticket,
            icon_color=self.telegram_icon_color,
            icon_emoji_id=self.telegram_icon_emoji_id,
            topic_type=topic_type
        )


