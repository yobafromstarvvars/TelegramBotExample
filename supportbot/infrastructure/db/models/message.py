from typing import List

from .base import BaseTelegramBotModel, intpk, created_at, updated_at, user_id, access_level_id

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String

from supportbot.core.models import dto



class MessageModel(BaseTelegramBotModel):
    __tablename__ = "telegram_bot_messages"

    id: Mapped[intpk]

    reply_to_message_id: Mapped[int | None] = mapped_column(ForeignKey("telegram_bot_messages", ondelete="NO ACTION", onupdate="CASCADE"))
    reply_to_message: Mapped["MessageModel"] = relationship()

    sender_id: Mapped[user_id]
    sender: Mapped["UserModel"] = relationship()

    ticket_id: Mapped[int | None] = mapped_column(ForeignKey("telegram_bot_tickets.id", ondelete="NO ACTION", onupdate="CASCADE"))
    ticket: Mapped["TicketModel"] = relationship()

    type_id: Mapped[int] = mapped_column(
        ForeignKey("telegram_bot_message_types.id", ondelete="NO ACTION", onupdate="CASCADE"),
        server_default="1",
        default="1"
    )
    type: Mapped["MessageTypeModel"] = relationship(
        primaryjoin="MessageTypeModel.id == MessageModel.type_id"
    )

    text: Mapped[str | None] = mapped_column(String(4096))

    access_level_id: Mapped[access_level_id]
    access_level: Mapped["AccessLevelModel"] = relationship()

    created_at: Mapped[created_at]
    updated_at: Mapped[updated_at]

    tg_messages: Mapped[List["TopicModel"]] = relationship(
        secondary="telegram_bot_telegram_messages",
        back_populates="messages"
    )

    def to_dto(
        self,
        reply_to_message: dto.Message | None = None,
        sender: dto.User | None = None,
        ticket: dto.Ticket | None = None,
        tg_messages: List | None = None
    ) -> dto.Message:
        return dto.Message(
            id=self.id,
            reply_to_message=reply_to_message,
            sender=sender,
            type=self.type.to_dto(),
            access_level=self.access_level.to_dto(),
            created_at=self.created_at,
            updated_at=self.updated_at,
            ticket=ticket,
            tg_messages=tg_messages,
            text=self.text
        )

