from .base import BaseTelegramBotModel, intpk
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String

from supportbot.core.models import dto



class AccessLevelModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_access_levels"

    id: Mapped[intpk]
    name: Mapped[str] = mapped_column(String(128), unique=True)
    can_read: Mapped[bool] = mapped_column(server_default="1")
    can_edit: Mapped[bool] = mapped_column(server_default="1")
    can_delete: Mapped[bool] = mapped_column(server_default="1")
    can_read_removed: Mapped[bool] = mapped_column(server_default="0")


    def to_dto(self) -> dto.AccessLevel:
        return dto.AccessLevel(
            id=self.id,
            name=self.name,
            can_read=self.can_read,
            can_edit=self.can_edit,
            can_delete=self.can_delete,
            can_read_removed=self.can_read_removed,
        )
