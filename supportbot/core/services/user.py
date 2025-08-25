import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import List

from supportbot.core.interfaces import UserGetter, UserUpserter
from supportbot.core.models import dto

logger = logging.getLogger(LoggerNames.DATABASE)

async def get_designers(dao: UserGetter) -> List[dto.User]:
    users = []
    designers = await dao.get_employees_by_role(dto.UserRole.DESIGNER)
    logger.debug("Successfully received designers", extra={"designers": designers})

    if designers:
        # In order to connect designers to users, we need to create a dictionary
        designers_by_id = {d.id: d for d in designers}
        users = await get_users_by_employee_ids(list(designers_by_id.keys()), dao)
        logger.debug("Received users by employee ids", extra={"designers_by_id": designers_by_id, "employee users": users})
        if users is not None:
            for user in users:
                user.employee = designers_by_id[user.employee.id]
            logger.debug("Successfully attached designers to telegram users", extra={"users dto": users})
    return users


async def get_users_by_employee_ids(employee_ids: List[int], dao: UserGetter) -> List[dto.User]:
    return await dao.get_users_by_employee_ids(employee_ids)


async def upsert_user(
    data: dto.User,
    bot: dto.BotDto,
    dao: UserUpserter
) -> dto.User:
    """
    Create user if doesn't exist else update its data
    :param bot:
    :param data: user data created from aiogram user data
    :param dao:
    :return: user dtozzzzzzzzzzzzz
    """
    user = await dao.upsert_user(data)
    await dao.commit()

    await dao.connect_user_to_bot(user_id=user.db_id, bot_id=bot.db_id)
    await dao.commit()

    return user



async def get_full_user(
    user: dto.User,
    chat: dto.Chat,
    dao: UserGetter
) -> dto.User:
    """
    Get client or employee data from tg user
    :param chat:
    :param user:
    :param dao:
    :return:
    """
    return user.to_full_user(
        employee=await dao.get_employee_by_id(user.employee.id) if user.employee else None,
        client=await dao.get_client_by_id(user.client.id) if user.client else None,
        as_employee=chat.is_supergroup
    )


