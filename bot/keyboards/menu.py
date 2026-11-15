from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

menu_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📋 Мои подписки")],
        [KeyboardButton(text="➕ Добавить подписку")],
        [
            KeyboardButton(text="🔔 Уведомления"),
            KeyboardButton(text="⚙️ Настройки"),
        ],
    ],
    resize_keyboard=True,
    input_field_placeholder="Выберите действие",
)