import datetime as dt

from .base import BaseTelegramBotModel, created_at, updated_at, intpk

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey


class MessageToTopicModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_telegram_messages"

    id: Mapped[intpk]

    topic_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_topics.id", ondelete="NO ACTION", onupdate="CASCADE")
    )

    message_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_messages.id", ondelete="NO ACTION", onupdate="CASCADE")
    )

    telegram_id: Mapped[int] = mapped_column(unique=True)
    reply_to_telegram_id: Mapped[int | None]
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]
    telegram_created_at: Mapped[dt.datetime]
    telegram_updated_at: Mapped[dt.datetime | None]