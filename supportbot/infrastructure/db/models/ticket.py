from typing import List

from .base import BaseTelegramBotModel, intpk, created_at, updated_at, user_id
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String

from supportbot.core.models import dto


class TicketModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_tickets"

    id: Mapped[intpk]

    client_id: Mapped[user_id]
    client: Mapped["UserModel"] = relationship(
        back_populates="tickets"
    )

    status_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_statuses.id", ondelete="NO ACTION", onupdate="CASCADE"),
        server_default="1",
        default="1"
    )
    status: Mapped["StatusModel"] = relationship()

    number: Mapped[str] = mapped_column(String(16))
    title: Mapped[str] = mapped_column(String(128))
    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    topics: Mapped[List["TopicModel"]] = relationship(
        back_populates="ticket"
    )


    def to_dto(
        self,
        client: dto.User | None = None,
        status: dto.TicketStatus | None = None
    ) -> dto.Ticket:
        return dto.Ticket(
            id=self.id,
            client=client or self.client.to_dto(),
            status=status or self.status.to_dto(),
            number=self.number,
            title=self.title,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )