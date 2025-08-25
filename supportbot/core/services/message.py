import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List

from supportbot.core.interfaces import MessageUpserter, MessageGetter
from supportbot.core.models import dto



logger = logging.getLogger(LoggerNames.CORE_SERVICES)



async def get_messages_by_ticket_id(ticket_id: int, dao: MessageGetter):
    return await dao.get_messages_by_ticket_id(ticket_id)



async def set_employee(
    message: dto.Message,
    dao: MessageUpserter
):
    pass


async def upsert_message(
    sender: dto.User,
    tg_message: dto.TgMessage,
    dao: MessageUpserter,
    ticket: dto.Ticket,
):
    logger.info("Create/update/get message process", )

    logger.info("Loading replied to msg", extra={"tg_message.reply_to_tg_message": tg_message.reply_to_tg_message})
    replied_to_msg = (
        await dao.get_by_tg_id(tg_message.reply_to_tg_message.id)
        if tg_message.reply_to_tg_message is not None
        else None
    )
    logger.debug("Loaded replied_to_msg from DB", extra={"replied_to_msg var type": type(replied_to_msg), "replied_to_msg": replied_to_msg})

    logger.info("Upserting message", extra={"tg_msg": tg_message, "sender": sender, "ticket": ticket, "replied_to_msg": replied_to_msg})
    saved_msg = await dao.upsert_message(
        tg_msg=tg_message,
        sender=sender,
        ticket=ticket,
        replied_to_msg=replied_to_msg
    )
    logger.debug("Saved message to DB, loaded to dto", extra={"saved_msg var type": type(saved_msg), "saved_msg": saved_msg})

    logger.info("Committing changes...")
    await dao.commit()

    return saved_msg



async def upsert_topic_messages(
    tg_msgs: List[dto.TgMessage],
    dao: MessageUpserter
) -> List[dto.TgMessage]:
    result = await dao.upsert_topic_messages(tg_msgs)
    await dao.commit()
    return result