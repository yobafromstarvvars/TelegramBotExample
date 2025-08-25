from typing import List

from .base import BaseTelegramBotModel, intpk

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String

from supportbot.core.models import dto


class ForumModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_forums"

    id: Mapped[intpk]
    telegram_id: Mapped[int] = mapped_column(unique=True)  # forum id in telegram
    name: Mapped[str] = mapped_column(String(255))

    type_id: Mapped[int | None] = mapped_column(
        ForeignKey(
        "telegram_bot_forum_types.id",
               ondelete="NO ACTION",
               onupdate="CASCADE"
        )
    )
    type: Mapped["ForumTypeModel"] = relationship()

    users: Mapped[List["UserModel"]] = relationship(
        back_populates="forums",
        secondary="telegram_bot_employees_to_forums"
    )

    def to_dto(self, forum_type: dto.ForumType) -> dto.Forum:
        return dto.Forum(
            tg_id=self.telegram_id,
            name=self.name,
            db_id=self.id,
            type=forum_type
        )
