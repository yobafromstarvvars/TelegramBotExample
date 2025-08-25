from dataclasses import dataclass




@dataclass
class AccessLevel:
    id: int
    name: str
    can_read: bool = False
    can_edit: bool = False
    can_delete: bool = False
    can_read_removed: bool = False