from .base import BaseTelegramBotModel, intpk

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from supportbot.core.models import dto


class TopicTypeModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_topic_types"

    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(128), unique=True)
    title: Mapped[str] = mapped_column(String(128), unique=True)

    def to_dto(self) -> dto.TopicType:
        return dto.TopicType(
            id=self.id,
            name=self.name,
            title=self.title,
        )
