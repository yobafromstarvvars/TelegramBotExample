#
# Processing messages for various reasons
#


from supportbot.bot.views.ticket import render_superuser_ticket
from supportbot.bot.keyboards.ticket import get_superuser_ticket_kb

from aiogram.types import Message, TelegramObject, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram import Bot
from typing import Union, Dict


from supportbot.core.models import dto



def build_superuser_ticket_msg_data(sender: dto.User, ticket: dto.Ticket) -> Dict:
    return dict(
        text=render_superuser_ticket(sender),
        # reply_markup=get_superuser_ticket_kb(ticket.id)
    )


def build_employee_ticket_msg_data(sender: dto.User, ticket: dto.Ticket) -> Dict:
    return dict(
        text=render_superuser_ticket(sender),
        # reply_markup=get_superuser_ticket_kb(ticket.id)
    )


def build_ticket_msg_data(text) -> Dict:
    return dict(
        text=text,
        # reply_markup=get_superuser_ticket_kb(ticket.id)
    )






# async def forward_message(
#         event: Union[TelegramObject, Message],
#         bot: Bot,
#         ticket_id: int,
#         chat_id: int,
#         **kwargs
# ):
#     text = render_admin_ticket(
#         ticket_text=event.text,
#         sender_first_name=getattr(event.from_user, "first_name", ""),
#         sender_last_name=getattr(event.from_user, "last_name", ""),
#         sender_username=getattr(event.from_user, "username", "")
#     )
#     kbd = get_forwarded_ticket_to_admin_kb(ticket_id=ticket_id)
#
#     return await bot.send_message(
#         chat_id=chat_id,  # admin chat id
#         text=text,
#         reply_markup=kbd
#     )