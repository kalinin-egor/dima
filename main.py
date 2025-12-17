import asyncio
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message


# Allow overriding token/manager via environment variables; fall back to provided defaults.
BOT_TOKEN = os.getenv("BOT_TOKEN", "8519963617:AAGJaBo7J6EBCXc-jjG4jy4VSg_qEcDAhpI")
MANAGER_USER_ID = int(os.getenv("MANAGER_USER_ID", "1485291708"))


async def handle_start(message: Message) -> None:
    await message.answer("Здравствуйте, какой у вас вопрос?")


async def handle_question(message: Message, bot: Bot) -> None:
    user = message.from_user
    user_info = (
        "Новый вопрос\n"
        f"ID: {user.id}\n"
        f"Username: @{user.username or 'нет'}\n"
        f"Имя: {user.full_name}\n"
        f"Вопрос: {message.text}"
    )
    await bot.send_message(MANAGER_USER_ID, user_info)
    await message.answer("Перенаправляю вас на менеджера")


async def main() -> None:
    bot = Bot(BOT_TOKEN)
    dp = Dispatcher()

    dp.message.register(handle_start, CommandStart())
    dp.message.register(handle_question, F.text)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
