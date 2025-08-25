import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from .base import BaseDao

from supportbot.infrastructure.db import models
from supportbot.core.utils import exceptions
from supportbot.core.models import dto
from supportbot.core.utils.exceptions import ForumNotFound

from sqlalchemy.dialects.mysql import insert
from sqlalchemy import select, update, ScalarResult, Result
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import selectinload, contains_eager

logger = logging.getLogger(LoggerNames.DATABASE)


class ForumDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.ForumModel, session)


    async def get_superuser_forums(self) -> List[dto.Forum]:
        result: ScalarResult[models.ForumModel] = await self.session.scalars(
            select(models.ForumModel)
            .join(models.ForumTypeModel, isouter=True)
            .join(models.EmployeeToForumModel)
            .join(models.UserModel)
            .join(models.AccessLevelModel, isouter=True)
            .filter(
                models.AccessLevelModel.name == "superuser",
                models.ForumTypeModel.name == "main"
            )
            .options(
                contains_eager(models.ForumModel.type)
            )
            .group_by(models.ForumModel.id)
        )
        forums = result.all()

        return [forum.to_dto(forum.type.to_dto()) for forum in forums]


    async def get_employee_forum(self, employee_id: int, forum_type: dto.ForumType) -> dto.Forum:
        result: ScalarResult[models.ForumModel] = await self.session.scalars(
            select(models.ForumModel)
            .join(models.ForumTypeModel, isouter=True)
            .join(models.EmployeeToForumModel)
            .join(models.UserModel)
            .join(models.UserToEmployeeModel)
            .filter(
                models.ForumTypeModel.name == forum_type.name,
                models.UserToEmployeeModel.employee_id == employee_id
            )
            .options(
                contains_eager(models.ForumModel.type)
            )
            .group_by(models.ForumModel.id)
        )

        try:
            forum = result.one()
        except NoResultFound as e:
            raise ForumNotFound from e

        return forum.to_dto(forum.type.to_dto())







