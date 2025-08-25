import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from .base import BaseDao

from supportbot.infrastructure.db import models
from supportbot.core.utils import exceptions
from supportbot.core.models import dto

from sqlalchemy.dialects.mysql import insert
from sqlalchemy import select, update, ScalarResult, Result
from sqlalchemy.exc import NoResultFound

logger = logging.getLogger(LoggerNames.DATABASE)


class EmployeeDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.EmployeeModel, session)


    async def get_employee_by_id(self, id_: int) -> dto.Employee | None:
        try:
            employee = await self._get_by_id(id_)
        except NoResultFound:
            return None
        return employee.to_dto()


    async def get_employees_by_id(self, id_: int) -> List[dto.Employee]:
        # TODO: not used anywhere yet
        result = await self.session.scalars(
            select(models.EmployeeModel)
            .filter_by(code=id_)
        )
        employees = result.all()
        return [e.to_dto() for e in employees]

    async def get_employees(self, **kwargs) -> List[dto.Employee]:
        result = await self.session.scalars(
            select(models.EmployeeModel)
            .filter_by(**kwargs)
        )
        employees = result.all()
        return [e.to_dto() for e in employees]


    async def get_employees_by_role(self, role_id: int) -> List[dto.Employee]:
        return await self.get_employees(State=role_id)







