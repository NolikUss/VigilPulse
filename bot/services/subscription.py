from datetime import date
from decimal import Decimal


from ..database.models.subscription import BillingPeriod, Subscription
from ..database.repositories.subscription import SubscriptionRepository
class SubscriptionService:
    def __init__(self, repository: SubscriptionRepository) -> None:
        self._repository = repository

    async def create(
        self,
        name: str,
        price: Decimal,
        currency: str,
        billing_period: BillingPeriod,
        next_payment: date,
    ) -> Subscription:
        subscription = Subscription(
            name=name,
            price=price,
            currency=currency,
            billing_period=billing_period,
            next_payment=next_payment,
        )

        return await self._repository.create(subscription)

    async def get_all(self) -> list[Subscription]:
        return await self._repository.get_all()

    async def get_by_id(self, subscription_id: int) -> Subscription | None:
        return await self._repository.get_by_id(subscription_id)

    async def delete(self, subscription_id: int) -> bool:
        subscription = await self._repository.get_by_id(subscription_id)

        if subscription is None:
            return False

        await self._repository.delete(subscription)
        return True