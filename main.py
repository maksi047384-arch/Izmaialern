import os
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(
            text="📢 Выбрать канал",
            callback_data="channels"
        )]
    ])
    await message.answer("Добро пожаловать в Izmaialern!", reply_markup=keyboard)

@dp.callback_query(F.data == "channels")
async def channels(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(
        "Чтобы подключить канал, добавь Izmaialern администратором канала. Затем напиши /start."
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
