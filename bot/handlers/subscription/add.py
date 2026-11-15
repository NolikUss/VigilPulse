from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from decimal import Decimal, InvalidOperation
from aiogram.types import ReplyKeyboardRemove
from datetime import datetime





from bot.states.subscription import AddSubscriptionState
from bot.keyboards.subscription import currency_keyboard
from bot.keyboards.subscription import billing_period_keyboard
from bot.database.models.subscription import BillingPeriod
from bot.database.repositories.subscription import SubscriptionRepository
from bot.database.session import async_session
from bot.keyboards.menu import menu_menu
from bot.services.subscription import SubscriptionService

router = Router()


@router.message(F.text == "➕ Добавить подписку")
async def add_subscription(
    message: Message,
    state: FSMContext,
) -> None:
    await state.set_state(AddSubscriptionState.name)

    await message.answer(
        "📝 Введите название подписки:"
    )

@router.message(AddSubscriptionState.name)
async def get_name(
    message: Message,
    state: FSMContext,
) -> None:
    await state.update_data(name=message.text)

    await state.set_state(AddSubscriptionState.price)

    await message.answer(
        "💰 Введите стоимость подписки:"
    )


@router.message(AddSubscriptionState.price)
async def get_price(
    message: Message,
    state: FSMContext,
) -> None:

    if message == None or not message.text:
        await message.answer(
            "❌ Пожалуйста, введите стоимость подписки."
        )
        return
    
    try:
        price = Decimal(message.text.replace(",", "."))
    except InvalidOperation:
        await message.answer(
            "❌ Стоимость должна быть числом.\n\nНапример: 9.99 или 500"
        )
        return

    if price <= 0:
        await message.answer(
            "❌ Стоимость должна быть больше нуля."
        )
        return

    await state.update_data(price=price)

    await state.set_state(AddSubscriptionState.currency)

    await message.answer(
        "💵 Выберите валюту:",
        reply_markup=currency_keyboard,
    )

@router.message(
    AddSubscriptionState.currency,
    F.text.in_(["USD", "RUB"]),
)
async def get_currency(
    message: Message,
    state: FSMContext,
) -> None:
    text = message.text

    if text is None:
        return

    await state.update_data(currency=text)

    await state.set_state(AddSubscriptionState.billing_period)

    await message.answer(
        "📅 Выберите период оплаты:",
        reply_markup=billing_period_keyboard,
    )



@router.message(
    AddSubscriptionState.billing_period,
    F.text.in_(["День", "Неделя", "Месяц", "Год"]),
)
async def get_billing_period(
    message: Message,
    state: FSMContext,
) -> None:
    text = message.text

    if text is None:
        return

    await state.update_data(billing_period=text)

    await state.set_state(AddSubscriptionState.next_payment)

    await message.answer(
        "📅 Введите дату следующего платежа в формате ДД.ММ.ГГГГ:",
        reply_markup=ReplyKeyboardRemove(),
    )

@router.message(AddSubscriptionState.billing_period)
async def invalid_billing_period(
    message: Message,
) -> None:
    await message.answer(
        "❌ Пожалуйста, выберите период с помощью кнопок."
    )

@router.message(AddSubscriptionState.next_payment)
async def get_next_payment(
    message: Message,
    state: FSMContext,
) -> None:
    text = message.text

    if text is None:
        return

    try:
        next_payment = datetime.strptime(
            text,
            "%d.%m.%Y",
        ).date()
    except ValueError:
        await message.answer(
            "❌ Неверный формат даты.\n"
            "Используйте формат ДД.ММ.ГГГГ"
        )
        return

    data = await state.get_data()

    async with async_session() as session:
        repository = SubscriptionRepository(session)
        service = SubscriptionService(repository)

        await service.create(
            name=data["name"],
            price=data["price"],
            currency=data["currency"],
            billing_period=BillingPeriod(data["billing_period"]),
            next_payment=next_payment,
        )

    await state.clear()

    await message.answer(
        "✅ Подписка успешно добавлена!",
        reply_markup=menu_menu,
    )