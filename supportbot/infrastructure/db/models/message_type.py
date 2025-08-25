from .base import BaseTelegramBotModel, intpk, created_at, updated_at, user_id, access_level_id

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String

from supportbot.core.models import dto


class MessageTypeModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_message_types"

    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(128), unique=True)


    def to_dto(self) -> dto.MessageType:
        return dto.MessageType(
            id=self.id,
            name=self.name
        )

