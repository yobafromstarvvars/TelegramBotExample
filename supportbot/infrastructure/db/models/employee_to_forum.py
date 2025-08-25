from .base import BaseTelegramBotModel, user_id

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey


class EmployeeToForumModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_employees_to_forums"

    employee_user_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_users.id", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )

    forum_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_forums.id", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )