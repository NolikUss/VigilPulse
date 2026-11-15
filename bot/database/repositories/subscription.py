from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from bot.database.models.subscription import Subscription


class SubscriptionRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def create(self, subscription: Subscription) -> Subscription:
        self._session.add(subscription)
        await self._session.commit()
        await self._session.refresh(subscription)
        return subscription

    async def get_all(self) -> list[Subscription]:
        result = await self._session.execute(select(Subscription))
        return list(result.scalars().all())

    async def get_by_id(self, subscription_id: int) -> Subscription | None:
        return await self._session.get(Subscription, subscription_id)

    async def update(self, subscription: Subscription) -> Subscription:
        await self._session.commit()
        await self._session.refresh(subscription)
        return subscription

    async def delete(self, subscription: Subscription) -> None:
        await self._session.delete(subscription)
        await self._session.commit()