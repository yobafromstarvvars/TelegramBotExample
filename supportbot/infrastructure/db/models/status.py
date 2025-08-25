from .base import BaseTelegramBotModel, intpk
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from supportbot.core.models import dto


class StatusModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_statuses"

    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(45), unique=True)
    title: Mapped[str] = mapped_column(String(100))
    is_active: Mapped[bool] = mapped_column(server_default="1")  # does the status mean that a ticket is closed or open

    def to_dto(self) -> dto.TicketStatus:
        return dto.TicketStatus(
            id=self.id,
            name=self.name,
            title=self.title,
            is_active=self.is_active
        )