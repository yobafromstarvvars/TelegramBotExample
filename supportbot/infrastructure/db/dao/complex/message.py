import typing
from typing import List

from dataclasses import dataclass

from supportbot.core.models import dto
from supportbot.core.interfaces.dal.message import MessageUpserter

# Todo: this prevents circular import error
if typing.TYPE_CHECKING:
    from supportbot.infrastructure.db.dao.holder import HolderDao



@dataclass
class MessageUpserterImpl(MessageUpserter):
    dao: "HolderDao"


    async def get_by_tg_id(self, tg_id: int) -> dto.Message | None:
        return await self.dao.message.get_by_tg_id(tg_id)

    async def get_messages_by_ticket_id(self, ticket_id: int) -> List[dto.Message]:
        return await self.dao.message.get_by_ticket_id(ticket_id)

    async def upsert_message(
        self,
        tg_msg: dto.TgMessage,
        sender: dto.User,
        ticket: dto.Ticket,
        replied_to_msg: dto.Message | None = None
    ) -> dto.Message:
        return await self.dao.message.upsert_message(tg_msg, sender, ticket)

    async def create_ticket(self, ticket: dto.Ticket) -> dto.Ticket:
        return await self.dao.ticket.create_ticket(ticket)

    async def get_ticket_by_client(self, client: dto.User) -> dto.Ticket | None:
        return await self.dao.ticket.get_ticket_by_client(client)

    async def get_ticket_by_employee(self, employee: dto.User, tg_msg: dto.TgMessage) -> dto.Ticket | None:
        return await self.dao.ticket.get_ticket_by_employee(employee, tg_msg)

    async def get_ticket_by_user(self, user: dto.User) -> dto.Ticket | None:
        return await self.dao.ticket.get_ticket_by_user(user)

    async def close_ticket(self, ticket: dto.Ticket) -> dto.Ticket:
        return await self.dao.ticket.close_ticket(ticket)

    async def get_admin_forums(self) -> typing.List[dto.Forum]:
        return await self.dao.forum.get_admin_forums()

    async def upsert_topic_messages(
        self,
        tg_msgs: List[dto.TgMessage]
    ) -> List[dto.TgMessage]:
        return await self.dao.message_to_topics.upsert_topic_messages(tg_msgs)


    async def commit(self) -> None:
        await self.dao.commit()

