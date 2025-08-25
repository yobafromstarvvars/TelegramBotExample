from supportbot.core.interfaces.dal import TicketUpserter
from supportbot.core.models import dto
from dataclasses import dataclass
from typing import List


@dataclass
class TicketUpserterImpl(TicketUpserter):
    dao: "HolderDao"

    async def delete_ticket_employee(self, ticket_id: int, employee_db_id: int) -> None:
        return await self.dao.ticket.delete_ticket_employee(ticket_id, employee_db_id)

    async def add_ticket_employee(self, ticket_id: int, employee_db_id: int) -> None:
        return await self.dao.ticket.add_ticket_employee(ticket_id, employee_db_id)

    async def commit(self) -> None:
        await self.dao.commit()