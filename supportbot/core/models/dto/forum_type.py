from dataclasses import dataclass




@dataclass
class ForumType:
    name: str
    id: int | None = None
