from typing import Protocol, List
from .base import Committer

from supportbot.core.models import dto




class TopicGetter(Protocol):
    async def get_topics_by_ticket(self, ticket: dto.Ticket) -> List[dto.Topic]:
        raise NotImplementedError

    async def get_topic_by_tg_id(self, ticket_id: int) -> dto.Topic | None:
        raise NotImplementedError

class TopicUpserter(Committer, TopicGetter, Protocol):
    async def upsert_topic(self, topic: dto.Topic) -> dto.Topic:
        raise NotImplementedError

    async def upsert_topics(self, topics: List[dto.Topic]) -> List[dto.Topic]:
        raise NotImplementedError


