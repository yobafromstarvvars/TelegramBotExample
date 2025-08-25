import logging
from supportbot.infrastructure.logger import LoggerNames

from typing import cast, TypedDict, List, Dict
from aiogram.types import TelegramObject, Message
from dishka.integrations.aiogram import AiogramMiddlewareData
from aiogram import Bot

from supportbot.core.models import dto
from supportbot.infrastructure.db.dao.holder import HolderDao
from supportbot.core.services.message import upsert_message, upsert_topic_messages
from supportbot.core.services.ticket import get_create_ticket
from supportbot.core.services.topic import (
    create_topic_title,
    upsert_topics,
    get_topics_by_ticket,
)
from .forum import ForumHandler

from supportbot.bot.utils.messages import build_superuser_ticket_msg_data, build_ticket_msg_data



logger = logging.getLogger(LoggerNames.BOT_SERVICES)




class LoadedData(TypedDict, total=False):
    message: dto.Message | None
    topic: dto.Topic | None
    ticket: dto.Ticket | None


class SentData(TypedDict, total=False):
    private_message: dto.TgMessage | None
    topic_messages: List[dto.TgMessage] | None


class MessageHandler:

    def __init__(
        self,
        *,
        dao: HolderDao,
        data: AiogramMiddlewareData,
        event: TelegramObject
    ):
        self.dao = dao
        self.data = data
        self.message = cast(Message, event)
        self.cache = LoadedData()


    async def get_message(self) -> dto.Message:
        """ Load incoming message. If the message not found by tg id, save it, otherwise update it """

        logger.info("Save ticket message", extra={"aiogram msg": self.message})

        if "message" in self.cache:
            return self.cache["message"]

        ticket = await self.get_ticket()
        return await save_message(self.data, self.message, self.dao, ticket)


    async def get_ticket(self) -> dto.Ticket:
        logger.info("Getting ticket")

        if "ticket" in self.cache:
            logger.debug("Getting ticket from cache")
            return self.cache["ticket"]
        if ticket := self.data.get("ticket"):
            logger.debug("Getting ticket from aiogram data")
            self.cache["ticket"] = ticket
            return self.cache["ticket"]

        tg_msg = dto.TgMessage.from_aiogram(self.message)
        user = self.data.get("user")
        self.cache["ticket"] = await get_create_ticket(sender=user, tg_msg=tg_msg, dao=self.dao.message_upserter)
        return self.cache["ticket"]


    async def get_create_ticket_topics(
            self,
            ticket: dto.Ticket,
            messages_str: str = ""  # todo: I don't know how to pass this here in any other way. Probably should break down the method into two (get and create)
    ):
        topics = await get_topics_by_ticket(ticket, self.dao.topic_upserter)
        if not topics:
            logger.info("This ticket doesn't have any topics. Creating new topics in all superuser forums")

            dishka = self.data["dishka_container"]
            forum_handler = await dishka.get(ForumHandler)

            logger.info("Get superuser forums")
            forums = await forum_handler.get_superuser_forums()  # get or create admin forums
            logger.debug("Superuser forums received", extra={"superuser forums": forums})

            assert forums, "Superuser forums not found"

            topic = dto.Topic(
                name=create_topic_title(ticket, messages_str),
                ticket=ticket
            )
            topics = await self.create_topic(topic, forums)

            return topics

        return topics


    async def send_message(self, message: dto.Message) -> dto.Message:
        """
        Send telegram messages to all connected topics and save them to DB.
        If topics don't exist, create a new one in admin forum
        """
        logger.info("Sending the new message to chats", extra={"message to send": message})

        assert message.ticket, "Ticket should be loaded in order to send the message"

        logger.debug(message.sender.as_employee)
        if message.sender.as_employee:
            # Employee sent a message, send to private chat (to a client)
            await self._create_private_messages([message])

        chat: dto.Chat = self.data["chat"]
        excluded_topics = [chat.topic_tg_id]  # do not send to the same topic that the message was sent to
        topics = await self.get_create_ticket_topics(
            ticket=message.ticket,
            messages_str=message.text
        )
        logger.debug("All topics for the ticket: %s" % topics)
        topics = [t for t in topics if t.tg_id not in excluded_topics]
        logger.debug("Topics for sending messages (without the sender's topic): %s" % topics)

        if topics:
            # Send if the message was sent from a client or the ticket has many employees
            msgs_to_send = [message]
            message.tg_messages = await self._create_topic_messages(msgs_to_send, topics)

        return message



    async def get_topic(self) -> dto.Topic:
        if "topic" in self.cache:
            return self.cache["topic"]

        aiogram_topic = self.data["message"]
        self.cache["topic"] = dto.Topic.from_aiogram(aiogram_topic)
        # msg = await self.get_message()
        # topics = await save_topic(self.data, msg, self.dao)



    async def add_ticket_employee(
            self,
            employee: dto.User,
            ticket: dto.Ticket,
            custom_topic_title: str | None = None,
            ticket_messages: List[dto.Message] | None = None
    ) -> None:
        """ Creating a new topic for the employee """
        dishka = self.data["dishka_container"]
        forum_handler = await dishka.get(ForumHandler)

        forum = await forum_handler.get_employee_forum(employee.employee.id)
        logger.debug("Employee (%s) forum: %s" % (employee, forum))

        topic = dto.Topic(name=custom_topic_title or ticket.title, ticket=ticket)
        tg_topics: List[dto.Topic] = await self.create_topic(
            topic=topic,
            forums=[forum],
        )

        logger.debug("Employee topics: %s" % tg_topics)

        await self._create_topic_messages(ticket_messages, tg_topics)


    async def create_topic(
            self,
            topic: dto.Topic,
            forums: List[dto.Forum]
    ) -> List[dto.Topic]:
        """
        Create
        There as many topics as there are forums
        """

        logger.info("Creating the topic in every forum", extra={"forums": forums})

        # Create topics in telegram
        tg_topics: List[dto.Topic] = await create_tg_topic(
            data=self.data,
            topic=topic,
            forums=forums,
        )
        logger.debug("Created tg topics: %s" % tg_topics, extra={"created tg topics": tg_topics})

        # Create topics in database
        return await upsert_topics(tg_topics, self.dao.topic_upserter)


    async def _create_private_messages(
            self,
            messages: List[dto.Message]
    ) -> List[dto.TgMessage]:
        """ Send message to a private chat and save the sent message in DB """

        created_tg_msgs = await create_private_messages(self.data, messages)
        return await upsert_topic_messages(
            tg_msgs=created_tg_msgs,
            dao=self.dao.message_upserter
        )



    async def _create_topic_messages(
            self,
            messages: List[dto.Message],
            topics: List[dto.Topic]
    ) -> List[dto.TgMessage]:
        """
        Combine creating tg msgs and db msgs
        Return a list of messages that have tg messages connected to them
        """
        assert messages, "List of messages cannot be empty"
        assert topics, "List of topics cannot be empty"

        created_tg_msgs = await create_topic_messages(self.data, messages, topics)
        return await upsert_topic_messages(
            tg_msgs=created_tg_msgs,
            dao=self.dao.message_upserter
        )


# ================================== #

async def save_message(
    data: AiogramMiddlewareData,
    aiogram_message: Message,
    dao: HolderDao,
    ticket: dto.Ticket,
) -> dto.Message:
    tg_msg = dto.TgMessage.from_aiogram(aiogram_message)
    user = data.get("user")
    topic: dto.Chat = data.get("topic")

    if user is None:
        raise ValueError("User not loaded")

    saved_message: dto.Message = await upsert_message(
        sender=user,
        tg_message=tg_msg,
        ticket=ticket,
        dao=dao.message_upserter
    )

    # Connect tg_msg to db msg
    tg_msg.message = saved_message
    # ToDO: topic should be loaded before this point (we shouldn't create it here)
    tg_msg.topic = topic
    tg_messages = await upsert_topic_messages(
        tg_msgs=[tg_msg],
        dao=dao.message_upserter
    )

    return saved_message



async def create_tg_topic(
    data: AiogramMiddlewareData,
    topic: dto.Topic,
    forums: List[dto.Forum],
) -> List[dto.Topic]:
    """ Create topics in telegram """

    bot: Bot = data.get("bot")
    if bot is None:
        raise ValueError("Bot instance is not found in aiogram middleware data")

    created_tg_topics = []
    for forum in forums:
        logger.info("Creating topic for forum %s" % forum)

        tg_topic = await bot.create_forum_topic(forum.tg_id, topic.name)
        logger.debug("Created telegram topic: %s" % tg_topic)

        tg_topic = dto.Topic.from_aiogram(tg_topic).with_data(
            ticket=topic.ticket,
            forum=forum
        )
        logger.debug("Converted aiogram message to dto: %s" % tg_topic)

        created_tg_topics.append(tg_topic)

    return created_tg_topics





async def create_private_messages(
        data: AiogramMiddlewareData,
        messages: List[dto.Message],
) -> List[dto.TgMessage]:
    """ Send telegram messages to private chats """

    bot: Bot = data.get("bot")
    if bot is None:
        raise ValueError("Bot instance is not found in aiogram middleware data")

    tg_messages = []
    for message in messages:
        aiogram_msg = await bot.send_message(message.ticket.client.tg_id, message.text)
        tg_message = dto.TgMessage.from_aiogram(aiogram_msg)
        tg_message.message = message
        tg_messages.append(tg_message)

    return tg_messages



async def create_topic_messages(
    data: AiogramMiddlewareData,
    messages: List[dto.Message],
    topics: List[dto.Topic]
) -> List[dto.TgMessage]:
    """
    Send messages to topics. Return sent telegram messages
    """

    bot: Bot = data.get("bot")
    if bot is None:
        raise ValueError("Bot instance is not found in aiogram middleware data")

    tg_messages = []
    for message in messages:
        # send to topics
        for topic in topics:
            logger.info("Creating message %s for topic %s" % (message, topic), extra={"creating_message": message, "topic": topic})

            aiogram_msg = await bot.send_message(
                topic.forum.tg_id,
                message.text,
                message_thread_id=topic.tg_id
            )
            tg_msg = dto.TgMessage.from_aiogram(aiogram_msg)
            tg_msg.message = message
            tg_msg.topic = topic
            tg_messages.append(tg_msg)

    logger.debug("Sent all messages to all topics", extra={"tg_messages": tg_messages})

    return tg_messages


