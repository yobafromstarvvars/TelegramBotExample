import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List

from supportbot.core.interfaces.dal import ForumGetter
from supportbot.core.models import dto



logger = logging.getLogger(LoggerNames.CORE_SERVICES)



async def get_superuser_forums(dao: ForumGetter) -> List[dto.Forum]:
    return await dao.get_superuser_forums()



async def get_main_employee_forum(employee_id: int, dao: ForumGetter) -> dto.Forum:
    forum_type = dto.ForumType(name="main")
    return await dao.get_employee_forum(employee_id, forum_type)
