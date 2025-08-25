import logging
from supportbot.infrastructure.logger import LoggerNames

from supportbot.core.models import dto


from supportbot.bot.views.commands import TICKET_EMPLOYEE, TICKET_SUPERUSER




logger = logging.getLogger(LoggerNames.BOT)



TICKET_ADMIN_TEMPLATE = (
    "<b>{sender}</b> "
    "\n{commands}"
    "\n\nНачните писать в этот чат, чтобы начать диалог с клиентом."
)

TICKET_EMPLOYEE_TEMPLATE = (
    "<b><u>Админ назначил вам тикет!</u></b>"
    "\n<b>{sender}</b> "
    "\n{commands}"
    "\n\nНачните писать в этот чат, чтобы начать диалог с клиентом."
)


def render_sender_name(
    sender_first_name: str = "",
    sender_last_name: str = "",
    sender_username: str = "",
) -> str:
    logger.debug("Rendering sender name", extra={
        "sender_first_name": sender_first_name,
        "sender_last_name": sender_last_name,
        "sender_username": sender_username
    })

    if not isinstance(sender_first_name, str):
        sender_first_name = ""
    if not isinstance(sender_last_name, str):
        sender_last_name = ""
    if not isinstance(sender_username, str):
        sender_username = ""

    sender_parts = []

    # Create username
    if sender_username:
        sender_parts.append(f"@{sender_username}")

    # Create full name
    full_name = f"{sender_last_name.strip()} {sender_first_name}".strip()
    if full_name:
        sender_parts.append(full_name)

    return " ".join(sender_parts)  # @username Full Name



def render_superuser_ticket(
    sender: dto.User
) -> str:
    sender = render_sender_name(
        sender_first_name=sender.first_name,
        sender_last_name=sender.last_name,
        sender_username=sender.username,
    )
    return TICKET_ADMIN_TEMPLATE.format(
        sender=sender,
        commands=TICKET_SUPERUSER
    )


def render_employee_ticket(
        sender: dto.User
) -> str:
    sender = render_sender_name(
        sender_first_name=sender.first_name,
        sender_last_name=sender.last_name,
        sender_username=sender.username,
    )
    return TICKET_EMPLOYEE_TEMPLATE.format(
        sender=sender,
        commands=TICKET_EMPLOYEE
    )