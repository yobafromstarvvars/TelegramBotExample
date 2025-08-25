from .base import BaseTelegramBotModel, intpk
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey

from supportbot.core.models import dto


class UserToBotModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_users_to_bots"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_users.id", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )

    bot_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_bots.id", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )
