import logging
from supportbot.infrastructure.logger import LoggerNames

from sqlalchemy.ext.asyncio import AsyncSession


from .base import BaseDao
from supportbot.infrastructure.db import models
from sqlalchemy.dialects.mysql import insert
from sqlalchemy import text
from sqlalchemy import select, update, ScalarResult
from sqlalchemy.exc import IntegrityError, MultipleResultsFound, NoResultFound
from sqlalchemy.orm import joinedload, contains_eager, selectinload

from supportbot.core.models import dto
from supportbot.core.utils.exceptions import TicketError, TooManyTicketsError, TicketNotFound
from typing import List, Sequence


logger = logging.getLogger(LoggerNames.DATABASE)


class TopicDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.TopicModel, session)


    async def upsert_topic(self, topic: dto.Topic) -> dto.Topic:
        kwargs = {
            "name": topic.name[:160],
            "telegram_icon_color": topic.icon_color,
            "telegram_icon_emoji_id": topic.icon_emoji_id,
        }
        result = await self.session.execute(
            insert(models.TopicModel)
            .values(
                telegram_id=topic.tg_id,
                forum_id=topic.forum.db_id,
                ticket_id=topic.ticket.id,
                **kwargs
            )
            .on_duplicate_key_update(
                **kwargs
            )
        )
        saved_topic = await self._get_by_tg_id(topic.tg_id)
        return saved_topic.to_dto(forum=topic.forum, ticket=topic.ticket, topic_type=topic.topic_type)

    async def upsert_topics(self, topics: List[dto.Topic]) -> List[dto.Topic]:
        data = [
            {
                "telegram_id": topic.tg_id,
                "forum_id": topic.forum.db_id,
                "ticket_id": topic.ticket.id,
                "name": topic.name[:128],  # limit the length
                "telegram_icon_color": topic.icon_color,
                "telegram_icon_emoji_id": topic.icon_emoji_id,
            } for topic in topics
        ]
        stmt = (
            insert(models.TopicModel)
            .values(data)
        )
        on_duplicate_key_stmt = stmt.on_duplicate_key_update(
            name=stmt.inserted.name,
            telegram_icon_color=stmt.inserted.telegram_icon_color,
            telegram_icon_emoji_id=stmt.inserted.telegram_icon_emoji_id
        )
        result = await self.session.execute(on_duplicate_key_stmt)

        # Make another request in order to get topics with db id (we can't get db id easily otherwise)
        ticket_topics = await self.get_topics_by_ticket(topics[0].ticket)
        return [
            tt for tt in ticket_topics
            if tt.tg_id in [topic.tg_id for topic in topics]
        ]


    async def _get_by_tg_id(self, tg_id: int) -> models.TopicModel | None:
        result: ScalarResult[models.TopicModel] = await self.session.scalars(
            select(models.TopicModel)
            .filter_by(telegram_id=tg_id)
        )
        if topic := result.one_or_none():
            return topic
        return None


    async def get_topic_by_tg_id(self, tg_id: int) -> dto.Topic | None:
        if topic := await self._get_by_tg_id(tg_id):
            return topic.to_dto()
        return None


    async def _get_many_by_tg_id(self, tg_ids: List[int]) -> Sequence[models.TopicModel]:
        result: ScalarResult[models.TopicModel] = await self.session.scalars(
            select(models.TopicModel)
            .filter(
                models.TopicModel.telegram_id.in_(tg_ids)
            )
        )
        return result.all()






    async def get_topics_by_ticket(self, ticket: dto.Ticket) -> List[dto.Topic]:
        result: ScalarResult[models.TopicModel] = await self.session.scalars(
            select(models.TopicModel)
            .options(
                joinedload(models.TopicModel.ticket).joinedload(models.TicketModel.status),
                joinedload(models.TopicModel.ticket).joinedload(models.TicketModel.client)
            )
            .options(
                joinedload(models.TopicModel.forum)
                .joinedload(models.ForumModel.type),
            )
            .options(
                joinedload(models.TopicModel.topic_type),
            )
            .filter(
                models.TopicModel.ticket_id == ticket.id
            )
        )
        topics = result.all()

        return [
            topic.to_dto(
                forum=topic.forum.to_dto(topic.forum.type),
                ticket=topic.ticket.to_dto(
                    client=topic.ticket.client.to_dto(
                    ),
                    status=topic.ticket.status.to_dto()
                ),
                topic_type=topic.topic_type.to_dto(),
            )
            for topic in topics
        ]





