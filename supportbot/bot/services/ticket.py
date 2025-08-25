import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List
from dishka import AsyncContainer

from supportbot.core.models import dto
from supportbot.core.services import (
    ticket as ticket_srvs,
    topic as topic_srvs
)
from supportbot.infrastructure.db.dao.holder import HolderDao
from supportbot.bot.services.message import MessageHandler

from supportbot.bot.views.ticket import render_employee_ticket



logger = logging.getLogger(LoggerNames.BOT_SERVICES)





def get_starter_messages(ticket: dto.Ticket) -> List[dto.Message]:
    """ Creating fake dto.Messages in order to add them to the ticket message history """
    return [
        dto.Message(
            sender=ticket.client,
            created_at=ticket.created_at,
            text=render_employee_ticket(ticket.client)
        )
    ]





async def add_ticket_employee(
        ticket: dto.Ticket,
        employee_user: dto.User,
        ticket_messages: List[dto.Message],
        dishka: AsyncContainer,
        note_message: dto.Message | None = None,
) -> None:
    logger.info("Adding employee %s to ticket %s" % (employee_user, ticket), extra={"ticket_messages": ticket_messages, "note_msg": note_message})

    dao = await dishka.get(HolderDao)

    # add employee to ticket
    await ticket_srvs.add_ticket_employee(
        ticket.id,
        employee_user.employee.id,
        dao.ticket_upserter
    )

    if employee_user.tg_id is not None:
        # if employee exists in tg, send to forum
        logger.info("Employee has a telegram forum, create topic")

        # Add note message to the list as the last msg
        if note_message is not None:
            logger.debug("Adding note message to the list of ticket messages")
            ticket_messages.append(note_message)

        # Add starter messages to the beginning of the list
        ticket_messages = get_starter_messages(ticket) + ticket_messages

        message_handler = await dishka.get(MessageHandler)
        await message_handler.add_ticket_employee(
            employee=employee_user,
            ticket=ticket,
            ticket_messages=ticket_messages,
            custom_topic_title=topic_srvs.create_topic_title(
                ticket,
                "  ".join([m.text for m in ticket_messages])
            )
        )


