from typing import Protocol, List
from supportbot.core.models import dto

from .ticket import TicketUpserter, TicketCloser
from .forum import ForumGetter



class MessageGetter(Protocol):
    async def get_by_tg_id(self, id_: int) -> dto.Message | None:
        raise NotImplementedError

    async def get_messages_by_ticket_id(self, ticket_id: int) -> List[dto.Message]:
        raise NotImplementedError



class MessageUpserter(ForumGetter, MessageGetter, TicketUpserter, TicketCloser, Protocol):
    async def upsert_message(
        self,
        tg_msg: dto.TgMessage,
        sender: dto.User,
        ticket: dto.Ticket,
        replied_to_msg: dto.Message | None = None
    ) -> dto.Message:
        raise NotImplementedError

    async def upsert_topic_messages(
        self,
        tg_msgs: List[dto.TgMessage]
    ) -> List[dto.TgMessage]:
        raise NotImplementedError
