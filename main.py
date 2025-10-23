import asyncio
import random
import logging
from aiogram import Bot, Dispatcher, Router
from aiogram.types import Message
from aiogram.filters import Command, CommandObject

logging.basicConfig(level=logging.INFO)

router = Router()

electrodes_info = """
Электроды для сварки:

1. УОНИ - универсальные для низкоуглеродистой стали
2. ОК 46.00 - для низкоуглеродистой и легированной стали
3. ЦЛ-11 - для чугуна
4. УОНИ-13/55 - для ответственных конструкций
"""

tips = [
    "Перед сваркой обязательно очистите металл от ржавчины и грязи.",
    "Используйте защитные очки и перчатки для безопасности.",
    "Правильный выбор тока увеличит качество шва.",
    "Не забывайте про заземление сварочного аппарата."
]

@router.message(Command("start"))
async def start_command(message: Message):
    """Обрабатывает команду /start и выводит меню."""
    await message.answer(
        "Привет! Я бот-сварщик.\n"
        "Доступные команды:\n"
        "/electrodes - информация по электродам\n"
        "/calculate <длина_шва_м> <диаметр_электрода_мм> - рассчитать расход электродов\n"
        "/tip - сварочный совет"
    )

@router.message(Command("electrodes"))
async def electrodes_command(message: Message):
    """Обрабатывает команду /electrodes и выводит информацию об электродах."""
    await message.answer(electrodes_info)

@router.message(Command("tip"))
async def tip_command(message: Message):
    """Обрабатывает команду /tip и выводит случайный совет."""
    advice = random.choice(tips)
    await message.answer(advice)

@router.message(Command("calculate"))
async def calculate_command(message: Message, command: CommandObject):
    """
    Обрабатывает команду /calculate и рассчитывает расход электродов.
    Использует CommandObject для удобного доступа к аргументам.
    """
    
    if command.args is None:
        return await message.answer(
            "Пожалуйста, используй формат: /calculate <длина_шва_м> <диаметр_электрода_мм>"
        )

    args = command.args.split()
    
    if len(args) != 2:
        return await message.answer(
            "Пожалуйста, предоставьте два аргумента: длину шва (м) и диаметр электрода (мм).\n"
            "Пример: /calculate 1.5 3"
        )
        
    try:
        length = float(args[0])  
        diameter = float(args[1])  

        electrode_length = 300  
        total_mm = length * 1000
 
        rods = total_mm / electrode_length
        
        required_rods = int(rods) if rods % 1 == 0 else int(rods) + 1
        
        await message.answer(
            f"Для шва длиной {length} м с электродом {diameter} мм потребуется примерно {required_rods} электродов (исходя из длины электрода 300 мм)."
        )
        
    except ValueError:
        await message.answer(
            "Ошибка: длина шва и диаметр электрода должны быть числами.\n"
            "Пожалуйста, используй формат: /calculate <длина_шва_м> <диаметр_электрода_мм>"
        )

async def main():
    """Основная функция запуска бота."""
    TOKEN = ""
    
    bot = Bot(token=TOKEN)

    dp = Dispatcher()
    dp.include_router(router)
    
    print("Бот запущен...")
    await dp.start_polling(bot, skip_updates=True)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен.")