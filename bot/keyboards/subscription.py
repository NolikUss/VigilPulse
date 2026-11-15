from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


currency_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="USD"),
            KeyboardButton(text="RUB"),
        ],
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder="Выберите валюту...",
)


billing_period_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="День"),
            KeyboardButton(text="Неделя"),
        ],
        [
            KeyboardButton(text="Месяц"),
            KeyboardButton(text="Год"),
        ],
    ],
    resize_keyboard=True,
    one_time_keyboard=True,
    input_field_placeholder="Выберите период оплаты...",
)