from sqlalchemy.ext.asyncio import AsyncSession

from . import (
    MessageDao,
    TicketDao,
    UserDao,
    EmployeeDao,
    ClientDao,
    TopicDao,
    ForumDao,
    MessageToTopicsDao,
    BotDao,

    MessageUpserterImpl,
    UserUpserterImpl,
    ChatHandler,
    TopicUpserterImpl,
    ForumUpserterImpl,
    TicketUpserterImpl
)





class HolderDao:
    def __init__(
        self,
        session: AsyncSession
    ) -> None:
        self.session = session
        self.message = MessageDao(self.session)
        self.ticket = TicketDao(self.session)
        self.user = UserDao(self.session)
        self.employee = EmployeeDao(self.session)
        self.client = ClientDao(self.session)
        self.topic = TopicDao(self.session)
        self.forum = ForumDao(self.session)
        self.message_to_topics = MessageToTopicsDao(self.session)
        self.bot = BotDao(self.session)


    async def commit(self) -> None:
        await self.session.commit()

    @property
    def message_upserter(self):
        return MessageUpserterImpl(dao=self)

    @property
    def user_upserter(self):
        return UserUpserterImpl(dao=self)

    @property
    def chat_handler(self):
        return ChatHandler(dao=self)

    @property
    def topic_upserter(self):
        return TopicUpserterImpl(dao=self)

    @property
    def forum_upserter(self):
        return ForumUpserterImpl(dao=self)

    @property
    def ticket_upserter(self):
        return TicketUpserterImpl(dao=self)