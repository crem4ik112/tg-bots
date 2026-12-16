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

load_dotenv()

tg_bot_token = os.getenv("TG_TOKEN")

dp = Dispatcher(storage=MemoryStorage())


class States(StatesGroup):
    waiting_name = State()
    waiting_age = State()

@dp.message(F.text == "/info")
async def info_command(message: Message, state: FSMContext):
    await message.answer("Введите имя", reply_markup= main_menu_keyboard)
    await state.set_state(States.waiting_name)

@dp.message(States.waiting_name)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name = message.text)
    await message.answer("Введите возраст")
    await state.set_state(States.waiting_age)

@dp.message(States.waiting_age)
async def process_age(message: Message, state: FSMContext):
    get_info = await state.get_data()
    age = int(message.text) + random.randint(1, 30)
    await message.answer(f"Привет {get_info['name']}, ты станешь киберспортсменом в {age} лет")
    await state.clear()

async def main():
    bot = Bot(token=tg_bot_token)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())