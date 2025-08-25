from typing import Protocol, List

from supportbot.core.models import dto
from supportbot.core.interfaces.dal.base import Committer



class ForumGetter(Protocol):
    async def get_superuser_forums(self) -> List[dto.Forum]:
        raise NotImplementedError

    async def get_employee_forum(self, employee_id: int, forum_type: dto.ForumType) -> dto.Forum:
        raise NotImplementedError


class ForumUpserter(Committer, ForumGetter, Protocol):
    pass
