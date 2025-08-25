from typing import List

from .base import BaseTelegramBotModel, intpk, created_at, access_level_id, updated_at
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String

from supportbot.core.models import dto

from .employee import EmployeeModel


class UserModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_users"

    id: Mapped[intpk]
    telegram_user_id: Mapped[int] = mapped_column(unique=True)
    first_name: Mapped[str | None] = mapped_column(String(64))
    last_name: Mapped[str | None] = mapped_column(String(64))
    username: Mapped[str | None] = mapped_column(String(32), unique=True)
    mock_id: Mapped[str] = mapped_column(unique=True)
    access_level_id: Mapped[access_level_id]
    created_at: Mapped[created_at]
    created_at: Mapped[updated_at]

    tickets: Mapped[List["TicketModel"]] = relationship(
        back_populates="client"
    )

    forums: Mapped[List["ForumModel"]] = relationship(
        back_populates="users",
        secondary="telegram_bot_employees_to_forums"
    )

    employee: Mapped[List[EmployeeModel]] = relationship(
        # back_populates="user",
        secondary="telegram_bot_users_to_employees",
    )
    # client: Mapped[List["ClientModel"]] = relationship()

    # forums: Mapped[List[ForumModel]] = relationship(
    #     secondary=EmployeeToForumModel.__tablename__,
    #     back_populates=ForumModel.__tablename__
    # )

    def to_dto(self, employee: int | None = None, client: int | None = None, is_bot: bool = False) -> dto.User:
        return dto.User(
            tg_id=self.telegram_user_id,
            access_level_id=self.access_level_id,
            db_id=self.id,
            first_name=self.first_name,
            last_name=self.last_name,
            username=self.username,
            employee=employee,
            client=client,
            is_bot=is_bot
        )
