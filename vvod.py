import asyncio
import random
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv
import os
import random

load_dotenv()

tg_bot_token = os.getenv("TG_TOKEN")
# Небольшое изменение dp

dp = Dispatcher(storage=MemoryStorage())

# Определяем, какие состояния будут у пользователей
class States(StatesGroup):
    waiting_name = State()
    waiting_age = State()
    waiting_number1 = State()
    waiting_number2 = State()
    waiting_name1 = State()
    waiting_name2 = State()
    waiting_name3 = State()
@dp.message(F.text=='/start')
async def start_command(message: Message, state: FSMContext):
    await message.answer("Введите имя")
    # Устанавливаем состояние на ожидание имени
    await state.set_state(States.waiting_name)


@dp.message(States.waiting_name)
async def process_name(message: Message, state: FSMContext):
    await message.answer(f"Приятно познакомиться, {message.text}!")
    await message.answer(f"Сколько тебе лет?")
    await state.set_state(States.waiting_age)

@dp.message(States.waiting_age)
async def process_age(message: Message, state: FSMContext):
    await message.answer(f"Регистрация в боте завершена!")
    await state.clear()  

@dp.message(F.text== "/sum")
async def sum_command(message: Message, state: FSMContext):
    await message.answer("Введите первое число")
    await state.set_state(States.waiting_number1)

@dp.message(States.waiting_number1)
async def process_number1(message: Message, state: FSMContext):
    await state.update_data(firstnumber = message.text)
    await message.answer("Введите второе число: ")
    await state.set_state(States.waiting_number2)

@dp.message(States.waiting_number2)
async def process_number2(message: Message, state: FSMContext):
    get_sum = await state.get_data()
    await message.answer(str(int(get_sum['firstnumber']) + int(message.text)))
    await state.clear() 



@dp.message(F.text == '/random_name')
async def best_name(message: Message, state: FSMContext):
    await message.answer("f Введите первое имя: ")
    await state.set_state(States.waiting_name1)


@dp.message(States.waiting_name1)
async def process_name1(message:  Message, state: FSMContext):
    await state.update_data(firstname = message.text)
    await message.answer("Введите второе имя: ")
    await state.set_state(States.waiting_name2)

@dp.message(States.waiting_name2)
async def process_name2(message: Message, state: FSMContext):
    await state.update_data(secondname = message.text)
    await message.answer("Введите третье имя: ")
    await state.set_state(States.waiting_name3)
    get_name = await state.get_data()
    spisok = [get_name['firstname'],get_name['secondname'],message.text]
    await message.answer(random.choice(spisok))                                                               





async def main():
    bot = Bot(token=tg_bot_token)
    await dp.start_polling(bot)



if __name__ == "__main__":
    asyncio.run(main())


