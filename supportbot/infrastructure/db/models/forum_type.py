from .base import BaseTelegramBotModel, intpk, created_at, updated_at, user_id, access_level_id

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String

from supportbot.core.models import dto


class ForumTypeModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_forum_types"

    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(128), unique=True)

    def to_dto(self) -> dto.ForumType:
        return dto.ForumType(
            id=self.id,
            name=self.name,
        )
