from typing import Protocol, List
from .base import Committer
from supportbot.core.models import dto




class UserGetter(Protocol):
    async def get_employee_by_id(self, id_: int) -> dto.Employee | None:
        raise NotImplementedError


    async def get_client_by_id(self, id_: int) -> dto.Client | None:
        raise NotImplementedError

    async def get_employees_by_role(self, role_id: int) -> List[dto.Employee]:
        raise NotImplementedError

    async def get_users_by_employee_ids(self, ids: List[int]) -> List[dto.User]:
        raise NotImplementedError


class UserUpserter(Committer, UserGetter, Protocol):  # TODO: why can we pass two parameters to the class??

    async def upsert_user(self, user: dto.User) -> dto.User:
        raise NotImplementedError

    async def connect_user_to_bot(self, user_id: int, bot_id: int) -> None:
        raise NotImplementedError
