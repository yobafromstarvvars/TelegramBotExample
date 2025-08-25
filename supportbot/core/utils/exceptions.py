class SupportBotError(Exception):
    notify_user = "Ошибка"
    description = ""



class UserNotFoundError(SupportBotError):
    notify_user = "Пользователь не найден"


class TicketError(SupportBotError):
    notify_user = "Что-то пошло не так с тикетом"


class TicketNotFound(SupportBotError):
    notify_user = "Тикет не был найден"


class TooManyTicketsError(SupportBotError):
    notify_user = "У клиента слишком много активных тикетов"


class InvalidChatType(SupportBotError):
    notify_user = "Неизвестный тип чата"


class DuplicateTicketEmployee(SupportBotError):
    notify_user = "Сотрудник уже относится к тикету"


# ========================================= #
# ============= Forums ==================== #
# ========================================= #

class ForumNotFound(SupportBotError):
    notify_user = "Форум сотрудника не найден"

