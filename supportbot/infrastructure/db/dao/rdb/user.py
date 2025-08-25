import logging
from supportbot.infrastructure.logger.config.models.enum import LoggerNames

from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from .base import BaseDao

from supportbot.infrastructure.db import models
from supportbot.core.utils import exceptions
from supportbot.core.models import dto

from sqlalchemy.dialects.mysql import insert
from sqlalchemy import select, update, ScalarResult, Result, Row
from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import selectinload




logger = logging.getLogger(LoggerNames.DATABASE)


class UserDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        # TODO: users should always be received taking bot_id into account. RIght now they are received even if they're users of another bot (i.e. Calendar Bot)
        super().__init__(models.UserModel, session)

    async def upsert_user(self, user: dto.User) -> dto.User:
        # TODO: error <sys>:0: SAWarning: fully NULL primary key identity cannot load any object.  This condition may raise an error in a future release.
        # 2025-07-16 17:29:46,808 INFO sqlalchemy.engine.Engine SELECT clients.code AS clients_code, clients.company AS clients_company, clients.name AS clients_name, clients.phone AS clients_phone
        # FROM clients

        kwargs = {
            "first_name": user.first_name,
            "last_name": user.last_name,
            "username": user.username
        }
        saved_user = await self.session.execute(
            insert(models.UserModel)
            .values(
                telegram_user_id=user.tg_id,
                **kwargs
            )
            .on_duplicate_key_update(
                **kwargs
            )
        )

        data = await self._get_full_user_by_tg_id(user.tg_id)
        employee_id = getattr(data.UserToEmployeeModel, "employee_id", None)
        employee = dto.Employee(id=employee_id) if employee_id else None
        client_id = getattr(data.UserToClientModel, "client_id", None)
        client = dto.Client(id=client_id) if client_id else None

        return data.UserModel.to_dto(
            client=client,
            employee=employee,
            is_bot=user.is_bot
        )


    async def _get_full_user_by_tg_id(self, tg_id: int) -> Row | None:
        result: Result[
            tuple[models.UserModel, models.UserToClientModel, models.UserToEmployeeModel]
        ] = await self.session.execute(
            select(
                models.UserModel,
                models.UserToClientModel,
                models.UserToEmployeeModel,
            )
            .filter_by(telegram_user_id=tg_id)
            .join(models.UserToClientModel, isouter=True)
            .join(models.UserToEmployeeModel, isouter=True)
        )

        return result.one_or_none()


    async def get_by_tg_id(self, tg_id: int):
        result: ScalarResult[models.UserModel] = await self.session.scalars(
            select(models.UserModel)
            .where(models.UserModel.telegram_user_id == tg_id)
        )
        try:
            user = result.one()
        except NoResultFound as e:
            raise exceptions.UserNotFoundError from e

        return user

    async def get_by_ticket(self, ticket: dto.Ticket) -> List[dto.User]:
        result: ScalarResult[models.UserModel] = await self.session.scalars(
            select(models.UserModel)
            .join(models.EmployeeToForumModel)
            .join(models.ForumModel)
            .join(models.TopicModel)
            .filter(
                models.TopicModel.ticket_id == ticket.id
            )
            .group_by(models.UserModel.id)
        )
        users = result.all()
        return [user.to_dto() for user in users]

    async def get_by_employee_ids(self, ids: List[int]) -> List[dto.User]:
        result: Result[
            tuple[models.UserModel, models.UserToClientModel, models.UserToEmployeeModel]
        ] = await self.session.execute(
            select(
                models.UserModel,
                models.UserToClientModel,
                models.UserToEmployeeModel,
            )
            .join(models.UserToBotModel)
            .join(models.BotModel)
            .join(models.UserToClientModel, isouter=True)
            .join(models.UserToEmployeeModel, isouter=True)
            .filter(
                models.UserToEmployeeModel.employee_id.in_(ids),
                # TODO: remake hardcoding to data from config
                models.BotModel.name == "support"
            )
        )
        data = result.all()
        users = []
        for item in data:
            employee_id = getattr(item.UserToEmployeeModel, "employee_id", None)
            employee = dto.Employee(id=employee_id) if employee_id else None
            client_id = getattr(item.UserToClientModel, "client_id", None)
            client = dto.Client(id=client_id) if client_id else None
            users.append(item.UserModel.to_dto(
                client=client,
                employee=employee
            ))
        return users




