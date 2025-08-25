from typing import Optional
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardMarkup
from aiogram.filters.callback_data import CallbackData


class SetTicketOperator(CallbackData, prefix="setTicketOperator"):
    ticket_id: int



# def get_forwarded_ticket_to_admin_kb(ticket_id: int) -> InlineKeyboardMarkup:
#     builder = InlineKeyboardBuilder()
#     builder.button(
#         text="Назначить",
#         callback_data=SetTicketOperator(ticket_id=ticket_id)
#     )
#     builder.button(
#         text="Взять на себя",
#         callback_data=SetTicketOperator(
#             ticket_id=ticket_id,
#             set_to_self=True
#         )
#     )
#     builder.adjust(1)
#     return builder.as_markup()



def get_superuser_ticket_kb(ticket_id: int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(
        text="Назначить",
        callback_data=SetTicketOperator(ticket_id=ticket_id)
    )
    builder.adjust(1)
    return builder.as_markup()