from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu_keyboard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Математика'),KeyboardButton(text="Текст")]
],

resize_keyboard=True)

second_menu_keybord = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text ="Плюс"),KeyboardButton(text='Минус'),
     KeyboardButton(text ="Умножить")]
],
resize_keyboard=True)