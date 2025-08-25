import logging

from sqlalchemy.ext.asyncio import AsyncSession

from supportbot.core.models import dto
from supportbot.infrastructure.logger.config.models.enum import LoggerNames
from .base import BaseDao
from supportbot.infrastructure.db import models
from sqlalchemy import text, insert, select, ScalarResult, delete, asc
from sqlalchemy.orm import joinedload, selectinload, contains_eager

from typing import List

from sqlalchemy.exc import NoResultFound, IntegrityError


logger = logging.getLogger(LoggerNames.DATABASE)


class MessageDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.MessageModel, session)


    async def get_by_tg_id(self, tg_id: int) -> dto.Message | None:
        result: ScalarResult[models.MessageModel] = await self.session.scalars(
            select(models.MessageModel)
            .join(models.MessageToTopicModel, isouter=True)
            .filter(
                models.MessageToTopicModel.telegram_id == tg_id
            )
            .options(
                joinedload(models.MessageModel.sender),
                joinedload(models.MessageModel.ticket),
            )
        )
        if message := result.one_or_none():
            return message.to_dto()



    async def upsert_message(
        self,
        tg_msg: dto.TgMessage,
        sender: dto.User,
        ticket: dto.Ticket,
        replied_to_msg: dto.Message | None = None
    ) -> dto.Message:
        logger.debug("Upserting message data", extra={"tg_msg": tg_msg, "sender": sender, "ticket": ticket, "repl_msg": replied_to_msg})
        result = await self.session.execute(
            insert(models.MessageModel).values(
                reply_to_message_id=replied_to_msg.id if replied_to_msg else None,
                sender_id=sender.db_id,
                ticket_id=ticket.id,
                # type_id=,
                # access_level_id=123,
                text=tg_msg.text,
                created_at=tg_msg.tg_created_at,
                updated_at=tg_msg.tg_updated_at
            )
        )
        saved_msg = await self._get_full_msg_by_id(result.inserted_primary_key[0])
        return saved_msg.to_dto(
            sender=sender,
            ticket=ticket,
            reply_to_message=replied_to_msg,
            tg_messages=[tg_msg]
        )


    async def select_last_tg_msg(self):
        result = await self.session.execute(
            select(models.MessageToTopicModel)
            .order_by(models.MessageToTopicModel.message_id)
            .limit(1)
        )
        return result.one()


    async def _get_full_msg_by_id(self, id_: int) -> models.MessageModel | None:
        result: ScalarResult[models.MessageModel] = await self.session.scalars(
            select(models.MessageModel)
            .options(
                selectinload(models.MessageModel.tg_messages),
                joinedload(models.MessageModel.sender),
                joinedload(models.MessageModel.type),
                joinedload(models.MessageModel.access_level)
            )
            .filter_by(id=id_)
        )
        return result.one_or_none()


    async def get_by_ticket_id(self, ticket_id: int) -> List[dto.Message]:
        result: ScalarResult[models.MessageModel] = await self.session.scalars(
            select(models.MessageModel)
            .join(models.TicketModel)
            .options(contains_eager(models.MessageModel.ticket))
            .options(joinedload(models.MessageModel.reply_to_message))
            .options(joinedload(models.MessageModel.sender))
            .options(joinedload(models.MessageModel.type))
            .options(joinedload(models.MessageModel.access_level))
            .filter(
                models.MessageModel.ticket_id == ticket_id,
            )
            .order_by(asc(models.MessageModel.id))
        )
        messages = result.all()

        return [
            msg.to_dto(
                ticket=msg.ticket,
                sender=msg.sender,
                reply_to_message=msg.reply_to_message
            ) for msg in messages
        ]

