# TODO: what is generic?
from typing import Generic, TypeVar
from sqlalchemy.ext.asyncio import AsyncSession

from supportbot.infrastructure.db.models import BaseTelegramBotModel, BasePostServiceModel

from sqlalchemy.exc import NoResultFound
from sqlalchemy.orm import DeclarativeBase




# TODO: what is this?
TelegramBotModel_co = TypeVar("TelegramBotModel_co", bound=BaseTelegramBotModel, covariant=True, contravariant=False)
PostServiceModel_co = TypeVar("PostServiceModel_co", bound=BasePostServiceModel, covariant=True, contravariant=False)


# type Model_co[TelegramBotModel_co] = TelegramBotModel_co | PostServiceModel_co







class BaseDao[Model_co: DeclarativeBase]:  # todo: what does it mean??
    def __init__(
        self,
        model: type[Model_co],  # TODO: what is type?
        session: AsyncSession
    ) -> None:
        self.model = model
        self.session = session


    async def _get_by_id(self, id_: int) -> Model_co:
        result = await self.session.get(self.model, id_)
        if result is None:
            raise NoResultFound

        return result

    async def _flush(self, *objects: BaseTelegramBotModel):
        await self.session.flush(objects)

    async def commit(self) -> None:
        await self.session.commit()