import enum


class SupportBotUpdateType(enum.Enum):
    NEW_TICKET = "new ticket"
    TICKET_MESSAGE = "ticket message"
    COMMAND = "command"