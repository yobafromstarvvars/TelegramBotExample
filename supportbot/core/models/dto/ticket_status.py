from dataclasses import dataclass



@dataclass
class TicketStatus:
    id: int
    name: str
    title: str
    is_active: str