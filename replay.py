import asyncio
import random
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv
import os
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from menu import main_menu_keyboard
from menu import second_menu_keybord 

load_dotenv()

dp = Dispatcher()
tg_bot_token = os.getenv("TG_TOKEN")



@dp.message(F.text=='/start')
async def start_command(message: Message, state: FSMContext):
    await message.answer("А",reply_markup= main_menu_keyboard)


@dp.message(F.text== "Математика")
async def button_one(message: Message):
    await message.delete()
    await message.answer("Б",reply_markup = second_menu_keybord)


@dp.message(F.text == 'Главное меню')
async def button_one(message: Message):
    await message.delete()
    await message.answer("В",reply_markup = main_menu_keyboard)


async def main():
    bot = Bot(token=tg_bot_token)
    await dp.start_polling(bot)



if __name__ == "__main__":
    asyncio.run(main())