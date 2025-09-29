import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from config import TOKEN
from handler import start, about, hard, new_task_button, new_task, all_task, comeback_menu, complete_task, number_complete, delete_task, number_delete, new_aim, profil, aim_profil

from scheduler import start_mailing
from states import Tasks, Task_Complete, Task_Delete, Aim_tasks_for_user

bot = Bot(token=TOKEN)
dp = Dispatcher()
dp.message.register(start, CommandStart())
dp.message.register(about, Command("about"))
dp.message.register(new_task_button, F.text == "Добавить задачу 📝")
dp.message.register(new_task, Tasks.task_name)
dp.message.register(hard, Tasks.task_hard)
dp.message.register(all_task, F.text == "Все задачи 📋")
dp.message.register(comeback_menu, F.text == "Вернуться назад ⬅️")
dp.message.register(complete_task, F.text == "Задача выполнена ✅")
dp.message.register(number_complete, Task_Complete.complete_task_class, F.text.isdigit())
dp.message.register(delete_task, F.text == "Удалить задачу ❌")
dp.message.register(number_delete, Task_Delete.delete_task_class, F.text.isdigit())
dp.message.register(new_aim, F.text == "Изменить цель 🎯")
dp.message.register(profil, F.text == "Профиль 📙")
dp.message.register(aim_profil, Aim_tasks_for_user.aim_task_for_us, F.text.isdigit())

async def main():
    start_mailing(bot)
    await dp.start_polling(bot)
    
if __name__ == '__main__':
    asyncio.run(main())
    