import asyncio
import os
# from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, CallbackQuery
from keyboards import get_reply, get_inline
from datetime import datetime
import google.generativeai as genai


load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")


bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Выберите кнопку",
                         reply_markup=get_reply())


@dp.message(F.text == "Узнать время")
async def time_now(message: Message):
    time = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Сейчас {time}")


@dp.message(F.text == "Привет!")
async def reply_hello(message: Message):
    await message.answer("И тебе тоже привет!")


@dp.message(Command("button"))
async def start_inline(message: Message):
    await message.answer("Вот твоя кнопка",
                         reply_markup=get_inline())


@dp.callback_query(F.data == 'button_pressed')
async def callback_button(callback: CallbackQuery):
    await callback.answer("Ты нажал на кнопку")
    await callback.message.answer("Отлично сработано")


@dp.message(F.text)
async def gemini_reply(message: Message):
    try:
        response = model.generate_content(message.text)
        await message.answer(response.text)
    except Exception as e:
        await message.answer(f"Ошибка от Gemini: {e}")




async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

