from .base import BaseTelegramBotModel

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey


class UserToClientModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_users_to_clients"

    telegram_bot_user_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_users.id", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )

    client_id: Mapped[int] = mapped_column(
        ForeignKey("clients.code", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )