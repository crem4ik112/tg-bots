from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu_keyboard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='📊 Кнопка 1'), KeyboardButton(text='✏️ Кнопка 2')],
    [KeyboardButton(text='👁 Кнопка 3')],
])