#
# Ticket operations such as set operator
#

from aiogram.types import CallbackQuery, Message
from aiogram import Router, Bot
from aiogram.filters.command import Command

from supportbot.infrastructure.db.dao.holder import HolderDao
from supportbot.core.models import dto

from supportbot.bot.views.commands import CLOSE_TICKET_COMMAND








async def close_ticket(
        message: Message,
        dao: HolderDao,
        user: dto.User,
        ticket: dto.Ticket,
        bot: Bot
):
    if not user.as_employee:
        await message.answer("Закрыть тикет на данный момент может только сотрудник")
        return

    await dao.ticket.close_ticket(ticket)
    await dao.commit()

    await bot.send_message(ticket.client.tg_id, "Тикет закрыт сотрудником. Надеемся, что Ваш вопрос был решён. \n\nЧтобы задать новый вопрос, начните писать ниже этого сообщения")
    await message.answer("Вы закрыли тикет. Он выслан администратору на проверку. Клиенту пришло уведомление о закрытии вопроса (в разработке)")






def setup() -> Router:
    router = Router()

    router.message.register(close_ticket, Command(CLOSE_TICKET_COMMAND))

    return router