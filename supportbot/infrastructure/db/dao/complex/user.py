import typing
from typing import List

from dataclasses import dataclass

from supportbot.core.models import dto
from supportbot.core.interfaces.dal.user import UserGetter

# Todo: this prevents circular import error
if typing.TYPE_CHECKING:
    from supportbot.infrastructure.db.dao.holder import HolderDao



@dataclass
class UserUpserterImpl(UserGetter):
    dao: "HolderDao"

    async def upsert_user(self, user: dto.User) -> dto.User:
        return await self.dao.user.upsert_user(user)


    async def get_employee_by_id(self, id_: int) -> dto.Employee | None:
        return await self.dao.employee.get_employee_by_id(id_)


    async def get_client_by_id(self, id_: int) -> dto.Client | None:
        return await self.dao.client.get_client_by_id(id_)

    async def get_employees_by_role(self, role_id: int) -> List[dto.Employee]:
        return await self.dao.employee.get_employees_by_role(role_id)

    async def get_users_by_employee_ids(self, ids: List[int]) -> List[dto.User]:
        return await self.dao.user.get_by_employee_ids(ids)

    async def connect_user_to_bot(self, user_id: int, bot_id: int) -> None:
        return await self.dao.bot.connect_user_to_bot(user_id, bot_id)

    async def commit(self) -> None:
        await self.dao.commit()

