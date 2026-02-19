import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command
from apscheduler.schedulers.asyncio import AsyncIOScheduler

TOKEN = "8561239791:AAHvO2GsRptVhjnVJzRZ59ojaV2f5a-DzZ4"
ADMIN_ID = 6439577908  # твой telegram id
CHAT_IDS = [-100XXXXXXXXX]  # сюда id чатов

bot = Bot(token=TOKEN)
dp = Dispatcher()

message_text = ""
photo_file_id = None

@dp.message(Command("set"))
async def set_message(message: Message):
    global message_text, photo_file_id
    
    if message.from_user.id != ADMIN_ID:
        return
    
    if message.photo:
        photo_file_id = message.photo[-1].file_id
        message_text = message.caption if message.caption else ""
    else:
        message_text = message.text.replace("/set ", "")
        photo_file_id = None

    await message.answer("Сообщение сохранено ✅")

async def send_scheduled():
    global message_text, photo_file_id
    
    if not message_text and not photo_file_id:
        return
    
    for chat_id in CHAT_IDS:
        if photo_file_id:
            await bot.send_photo(chat_id, photo_file_id, caption=message_text)
        else:
            await bot.send_message(chat_id, message_text)

async def main():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(send_scheduled, "interval", hours=4)
    scheduler.start()
    await dp.start_polling(bot)

asyncio.run(main())
@dp.message()
async def get_id(message: Message):
    print(message.chat.id)
