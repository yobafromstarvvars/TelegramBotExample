from typing import Protocol, List
from .base import Committer

from supportbot.core.models import dto



class TicketGetter(Protocol):
    async def get_ticket_by_client(self, client: dto.User) -> dto.Ticket | None:
        raise NotImplementedError

    async def get_ticket_by_employee(self, employee: dto.User, tg_msg: dto.TgMessage) -> dto.Ticket | None:
        raise NotImplementedError

    async def get_ticket_by_user(self, user: dto.User) -> dto.Ticket | None:
        raise NotImplementedError



class TicketUpserter(Committer, TicketGetter, Protocol):
    # async def upsert_ticket(self, *, client: dto.User, number: str) -> dto.Ticket:
    #     raise NotImplementedError


    async def update_ticket(self, **kwargs) -> dto.Ticket:
        raise NotImplementedError


    async def create_ticket(self, ticket: dto.Ticket) -> dto.Ticket:
        raise NotImplementedError


    async def delete_ticket_employee(self, ticket_id: int, employee_db_id: int) -> None:
        raise NotImplementedError

    async def add_ticket_employee(self, ticket_id: int, employee_db_id: int) -> None:
        raise NotImplementedError



class TicketCloser(Committer, Protocol):
    async def close_ticket(self, ticket: dto.Ticket) -> dto.Ticket:
        raise NotImplementedError

