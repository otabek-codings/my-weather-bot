import asyncio
import aiohttp
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart

TOKEN = "8735345050:AAFv5vfxeQPy1I0EvsvjGtgLEl7IHwp4eYk"
API_KEY = "184d8c5c1c8f91952d3c2bdb6025c76c"

# Tashkent uchun ob-havo API
API_URL = "https://api.openweathermap.org/data/2.5/weather?q=Tashkent&appid=" + API_KEY + "&units=metric"

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def get_weather():
    async with aiohttp.ClientSession() as session:
        async with session.get(API_URL) as response:
            data = await response.json()
            
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            
            return f"{temp}°C, {desc}"
    
    return "Xatolik yuz berdi"

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    weather = await get_weather()
    await message.answer(f"Assalomu alaykum! 🌤\n\nToshkent ob-havosi:\n{weather}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())