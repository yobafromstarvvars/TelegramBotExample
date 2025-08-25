from .base import BaseTelegramBotModel

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey


class UserToEmployeeModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_users_to_employees"

    telegram_bot_user_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_users.id", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("kurier.code", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )