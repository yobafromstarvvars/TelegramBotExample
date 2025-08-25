from typing import List
from dishka import Provider

from .DpProvider import DpProvider
from .idp_provider import BotIdpProvider
from .message_provider import MessageHandlerProvider
from .forum_handler_provider import ForumHandlerProvider

def get_providers() -> List[Provider]:
    return [
        DpProvider(),
        BotIdpProvider(),
        MessageHandlerProvider(),
        ForumHandlerProvider(),
    ]