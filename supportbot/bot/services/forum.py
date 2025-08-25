from typing import cast, TypedDict, List
from aiogram.types import TelegramObject, Message
from dishka.integrations.aiogram import AiogramMiddlewareData

from supportbot.core.models import dto
from supportbot.infrastructure.db.dao.holder import HolderDao

from supportbot.core.services.forum import get_superuser_forums, get_main_employee_forum





class LoadedData(TypedDict, total=False):
    forum: dto.Forum | None


class ForumHandler:

    def __init__(
        self,
        *,
        dao: HolderDao,
        data: AiogramMiddlewareData,
        event: TelegramObject
    ):
        self.dao = dao
        self.data = data
        self.event = event
        self.cache = LoadedData()


    async def get_forum(self) -> dto.Forum:
        if "forum" in self.cache:
            return self.cache["forum"]

    async def get_superuser_forums(self) -> List[dto.Forum]:
        return await get_superuser_forums(dao=self.dao.forum_upserter)


    async def get_employee_forum(self, employee_id):
        return await get_main_employee_forum(employee_id, self.dao.forum_upserter)









# async def create_forum(
#     data: AiogramMiddlewareData,
#     message: Message,
#     dao: HolderDao
# ) -> dto.Message:
#     pass
#
