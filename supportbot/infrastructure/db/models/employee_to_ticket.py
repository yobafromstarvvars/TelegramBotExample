from .base import BaseTelegramBotModel, user_id

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import ForeignKey


class EmployeeToTicketModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_employees_to_tickets"

    employee_id: Mapped[int] = mapped_column(
        primary_key=True
    )

    ticket_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_tickets.id", ondelete="NO ACTION", onupdate="CASCADE"),
        primary_key=True
    )