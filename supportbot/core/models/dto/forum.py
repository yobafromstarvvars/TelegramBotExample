from dataclasses import dataclass
from typing import Optional




@dataclass
class Forum:
    tg_id: int
    name: str
    db_id: int | None = None
    type: Optional["ForumType"] = None
