import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List

from supportbot.core.interfaces.dal import MessageUpserter, TicketUpserter, TicketGetter
from supportbot.core.models import dto

from supportbot.core.utils.generator import generate_random_string


logger = logging.getLogger(LoggerNames.CORE_SERVICES)


def create_ticket_number() -> str:
    return generate_random_string(8)


def create_ticket_title(ticket_number: str) -> str:
    return "Тикет %s" % ticket_number


async def create_ticket(
    dao: MessageUpserter,
    client: dto.User,
    status: dto.TicketStatus | None = None,
    number: str | None = None,
    title: str | None = None
):
    ticket_number = number or create_ticket_number()
    result = await dao.create_ticket(dto.Ticket(
        client=client,
        number=ticket_number,
        title=title or create_ticket_title(ticket_number),
    ))
    await dao.commit()
    return result



async def get_create_ticket(
    sender: dto.User,
    dao: MessageUpserter,
    tg_msg: dto.TgMessage,
    status: dto.TicketStatus | None = None,
    number: str | None = None,
    title: str | None = None,
):
    logger.info("Getting ticket")

    if sender.as_employee:
        # message is from an employee perspective (get employee ticket)
        # always finds, raises an exception if not found
        logger.info("Sender is employee. Get ticket by employee")
        ticket = await dao.get_ticket_by_employee(sender, tg_msg)
    else:
        # message is from a client perspective (get client ticket)
        # if it doesn't exist, create
        logger.info("Sender is client. Get ticket by client")
        if (ticket := await dao.get_ticket_by_client(sender)) is None:
            ticket = await create_ticket(client=sender, dao=dao, number=number, title=title, status=status)

    logger.debug("Ticket created/found in DB", extra={"ticket var type": type(ticket), "ticket": ticket})

    return ticket



async def delete_ticket_employee(ticket_id: int, employee_db_id: int, dao: TicketUpserter):
    await dao.delete_ticket_employee(ticket_id, ticket_id)
    await dao.commit()


async def add_ticket_employee(ticket_id: int, employee_db_id: int, dao: TicketUpserter) -> None:
    await dao.add_ticket_employee(ticket_id=ticket_id, employee_db_id=employee_db_id)
    await dao.commit()




