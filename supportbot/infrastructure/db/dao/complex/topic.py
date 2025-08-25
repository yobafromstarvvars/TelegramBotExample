from supportbot.core.interfaces.dal import TopicUpserter
from supportbot.core.models import dto
from dataclasses import dataclass
from typing import List


@dataclass
class TopicUpserterImpl(TopicUpserter):
    dao: "HolderDao"

    async def upsert_topic(self, topic: dto.Topic) -> dto.Topic:
        return await self.dao.topic.upsert_topic(topic)

    async def upsert_topics(self, topics: List[dto.Topic]) -> List[dto.Topic]:
        return await self.dao.topic.upsert_topics(topics)

    async def get_topics_by_ticket(self, ticket: dto.Ticket) -> List[dto.Topic]:
        return await self.dao.topic.get_topics_by_ticket(ticket)

    async def get_topic_by_tg_id(self, ticket_id: int) -> dto.Topic | None:
        return await self.dao.topic.get_topic_by_tg_id(ticket_id)

    async def commit(self) -> None:
        await self.dao.commit()