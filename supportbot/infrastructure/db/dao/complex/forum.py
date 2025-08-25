import typing
from typing import List

from dataclasses import dataclass

from supportbot.core.models import dto
from supportbot.core.interfaces.dal.forum import ForumUpserter

# Todo: this prevents circular import error
if typing.TYPE_CHECKING:
    from supportbot.infrastructure.db.dao.holder import HolderDao






@dataclass
class ForumUpserterImpl(ForumUpserter):
    dao: "HolderDao"

    async def get_superuser_forums(self) -> List[dto.Forum]:
        return await self.dao.forum.get_superuser_forums()

    async def get_employee_forum(self, employee_id: int, forum_type: dto.ForumType) -> dto.Forum:
        return await self.dao.forum.get_employee_forum(employee_id, forum_type)

    async def commit(self) -> None:
        await self.dao.commit()

