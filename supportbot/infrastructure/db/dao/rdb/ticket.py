import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from .base import BaseDao
from supportbot.infrastructure.db import models
from sqlalchemy import insert, select, update, ScalarResult, Result
from sqlalchemy.exc import IntegrityError, MultipleResultsFound, NoResultFound
from sqlalchemy.orm import joinedload, contains_eager, selectinload

from supportbot.core.models import dto
from supportbot.core.utils.exceptions import (
    TicketError,
    TooManyTicketsError,
    TicketNotFound,
    DuplicateTicketEmployee
)



logger = logging.getLogger(LoggerNames.DATABASE)


class TicketDao(BaseDao):

    def __init__(
            self, session: AsyncSession
    ) -> None:
        super().__init__(models.TicketModel, session)

    async def update_main_message_id(
        self,
        id_: int,
        discussion_message_id: int
    ):
        result = await self.session.execute(
            update(self.model).where(self.model.id == id_).values(main_message_id=discussion_message_id)
        )
        logger.info(f"{result=}")
        await self.session.commit()


    async def create_ticket(self, ticket: dto.Ticket) -> dto.Ticket:
        kwargs = dict(
            client_id=ticket.client.db_id,
            number=ticket.number,
            title=ticket.title
        )
        if ticket.status:
            kwargs["status_id"] = ticket.status.id

        result = await self.session.execute(
            insert(models.TicketModel)
            .values(**kwargs)
        )

        saved_ticket = await self.get_by_id(result.inserted_primary_key[0])
        saved_ticket.client = ticket.client
        return saved_ticket

    async def get_by_id(self, id_: int) -> dto.Ticket | None:
        result: ScalarResult[models.TicketModel] = await self.session.scalars(
            select(models.TicketModel)
            .options(
                joinedload(models.TicketModel.status),
                joinedload(models.TicketModel.client)
            )
            .filter_by(id=id_)
        )
        if ticket := result.one_or_none():
            return ticket.to_dto()
        return None


    async def get_ticket_by_client(self, client: dto.User) -> dto.Ticket | None:
        result: ScalarResult[models.TicketModel] = await self.session.scalars(
            select(models.TicketModel)
            .join(models.StatusModel, isouter=True)
            .options(joinedload(models.TicketModel.client))
            .options(contains_eager(models.TicketModel.status))
            .filter(
                models.TicketModel.client_id == client.db_id,
                models.StatusModel.name != "closed"
            )
        )
        try:
            ticket = result.one_or_none()
        except MultipleResultsFound as e:
            raise TooManyTicketsError from e

        return ticket.to_dto(client=client) if ticket else None


    async def get_ticket_by_employee(self, employee: dto.User, tg_msg: dto.TgMessage) -> dto.Ticket | None:
        query = (
            select(models.TicketModel)
            .join(models.StatusModel, isouter=True)
            .join(models.TopicModel, isouter=True)
            .join(models.ForumModel, isouter=True)
            .join(models.ForumModel.users, isouter=True)  # connects by client_id but shouldn't
            .options(
                joinedload(models.TicketModel.client),  # o2o
                # selectinload(models.TicketModel.topics),  # o2m
                contains_eager(models.TicketModel.status),  # o2o
            )
            .filter(
                models.UserModel.id == employee.db_id,
                models.StatusModel.name != "closed",
                models.TopicModel.telegram_id == tg_msg.topic_tg_id
            )
        )
        result: ScalarResult[models.TicketModel] = await self.session.scalars(query)
        try:
            ticket = result.one()
        except MultipleResultsFound as e:
            raise TooManyTicketsError from e
        except NoResultFound as e:
            logger.error("Used query: %s" % query.compile(compile_kwargs={"literal_binds": True}))
            raise TicketNotFound from e

        return ticket.to_dto() if ticket else None


    async def get_ticket_by_user(self, user: dto.User) -> dto.Ticket | None:
        if user.as_employee:
            ticket = await self.get_ticket_by_employee(user)
        else:
            ticket = await self.get_ticket_by_client(user)

        return ticket

    async def get_by_topic_tg_id(self, topic_id: int) -> dto.Ticket | None:
        result: ScalarResult[models.TicketModel] = await self.session.scalars(
            select(models.TicketModel)
            .join(models.StatusModel, isouter=True)
            .join(models.TopicModel)
            .options(joinedload(models.TicketModel.client))
            .options(contains_eager(models.TicketModel.status))
            .filter(
                models.TopicModel.telegram_id == topic_id,
                models.StatusModel.name != "closed"
            )
        )
        try:
            ticket = result.one_or_none()
        except MultipleResultsFound as e:
            raise TooManyTicketsError from e

        return ticket.to_dto() if ticket else None


    async def delete_ticket_employee(self, ticket_id: int, employee_db_id: int) -> None:
        pass


    async def add_ticket_employee(self, ticket_id: int, employee_db_id: int) -> None:
        try:
            result: Result = await self.session.execute(
                insert(models.EmployeeToTicketModel)
                .values(
                    ticket_id=ticket_id,
                    employee_id=employee_db_id,
                )
            )
        except IntegrityError as e:
            raise DuplicateTicketEmployee from e


    async def close_ticket(self, ticket: dto.Ticket) -> dto.Ticket:
        # FIXME: status shoulbe received dynamically
        result = await self.session.execute(
            update(models.TicketModel)
            .values(status_id="2")
            .filter_by(id=ticket.id)
        )





