from .base import BaseTelegramBotModel, intpk
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from supportbot.core.models import dto


class BotModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_bots"

    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(128))

    def to_dto(self) -> dto.BotDto:
        return dto.BotDto(
            db_id=self.id,
            name=self.name,
        )
