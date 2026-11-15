from aiogram.fsm.state import State, StatesGroup


class AddSubscriptionState(StatesGroup):
    name = State()
    price = State()
    currency = State()
    billing_period = State()
    next_payment = State()