from supportbot.core.interfaces.dal import TopicUpserter, TopicGetter
from supportbot.core.models import dto
from typing import List




def create_topic_title(
        ticket: dto.Ticket,
        messages_text: str
) -> str:
    topic_title = "%s. %s: %s" % (
        ticket.created_at.strftime("%d.%m"),
        ticket.client.fullname.title(),
        messages_text
    )
    return topic_title[:124] + "..."



async def upsert_topics(
    topics: List[dto.Topic],
    dao: TopicUpserter,
) -> List[dto.Topic]:
    result = await dao.upsert_topics(topics)
    await dao.commit()
    return result


async def upsert_topic(
    topic: dto.Topic,
    dao: TopicUpserter,
) -> dto.Topic:
    result = await dao.upsert_topic(topic)
    await dao.commit()
    return result



async def get_topic_by_ticket(ticket: dto.Ticket, dao: TopicGetter):
    return await dao.get_topics_by_ticket(ticket)


async def get_topic_by_tg_id(topic_id: int, dao: TopicGetter) -> dto.Topic | None:
    return await dao.get_topic_by_tg_id(topic_id)



async def get_topics_by_ticket(ticket: dto.Ticket, dao: TopicGetter) -> List[dto.Topic]:
    return await dao.get_topics_by_ticket(ticket)



