from dataclasses import dataclass, field
import datetime as dt

from supportbot.core.models.dto.ticket_status import TicketStatus
from supportbot.core.models.dto.user import User




@dataclass
class Ticket:
    client: User
    number: str
    title: str
    id: int | None = None
    status: TicketStatus | None = field(default=None)
    employees: User | None = field(default=None)
    created_at: dt.datetime | None = None
    updated_at: dt.datetime | None = None
