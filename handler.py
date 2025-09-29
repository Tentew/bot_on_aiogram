from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from database import get_tasks, save_tasks, get_stata_tasks, get_hard, update_stata, add_user
from keyboards import button_global_menu, button_hard, button_comeback, button_complete_delete_and_comeback, button_complete_and_comeback, button_profil
from states import Tasks, Task_Complete, Task_Delete, Aim_tasks_for_user



async def start(message: Message):
    user_id = message.from_user.id
    add_user(user_id)
    await message.answer(text=f"Привет, твой личный планировщик MIH👋 \n Приятно познакомиться 😁",reply_markup=button_global_menu)

async def about(message: Message):
    user_id = message.from_user.id
    add_user(user_id)
    await message.answer(text="""Добро пожаловать в планировщик под названием МIH🤗 
                         \nЗдесь ты сможешь записывать свои задачи, чтобы про них не забывать📋
                         \nС легкостью их редактировать и не только❤️
                         \nТак же есть система достижений за каждую выполненую цель, что скрасит твое выполнение задач😁""")

async def new_task_button(message: Message, state: FSMContext):
    await state.set_state(Tasks.task_name)
    await message.answer(text = f"Здесь вы можете добавить задачи 🤗. Запишите задачу(только 1, сразу несколько не получиться 😔):", reply_markup=button_comeback)
    
async def new_task(message: Message, state: FSMContext):
    if message.text == "Вернуться назад ⬅️":
        await message.answer(text="Вы вернулись назад ❤️", reply_markup=button_global_menu)
        await state.clear()
        return
    
    await state.update_data(task_name=message.text.strip())
    await message.answer(text=f"Теперь выбери сложность задачи 🗣️: ", reply_markup=button_hard)
    await state.set_state(Tasks.task_hard)

async def hard(message: Message, state: FSMContext):
    user_id = message.from_user.id  
    text = message.text
    if message.text == "Вернуться назад ⬅️":
        await message.answer(text="Вы вернулись назад ❤️", reply_markup=button_global_menu)
        await state.clear()
        return
    
    if message.text in ["Высокая 🔥", "Средняя ❄️", "Легкая ☀️", "Без сложности ☁️"]:
        data = await state.get_data()
        task_name = data.get('task_name')
        if not task_name:
            await message.answer("Ошибка: задача не найдена 😦", reply_markup=button_comeback)
            await state.clear()
            return
    
        tasks_list = get_tasks(user_id)
        hard_list = get_hard(user_id)
        
        tasks_list.append(task_name)
        hard_list.append(text)

        save_tasks(user_id, tasks_list, hard_list)
        lower_task_name = task_name.lower()
        lower_text = text.lower()
        await message.answer(text=f"Задача: {lower_task_name} \nCложность: {lower_text} \n💚 записана 💚", reply_markup=button_complete_and_comeback)
        await state.clear()
    else:
        await message.answer("Пожалуйста, выберите из предложенных вариантов 😁: ", reply_markup=button_hard)
        
async def all_task(message: Message):
    user_id = message.from_user.id
    task_read = get_tasks(user_id)
    stats = get_hard(user_id)
    print(stats)
    
    if not task_read:
        await message.answer(text="Список задач пуст 😦", reply_markup=button_complete_and_comeback)
        return

    task_text = ""
    for i, (task, hard) in enumerate(zip(task_read, stats), 1):
        task_text += f"Задача: {i}. {task}. \nСложность: {hard.lower()}\n"
        
    await message.answer(f"Ваш список задач 👀: \n{task_text}", reply_markup=button_complete_delete_and_comeback)

async def comeback_menu(message: Message):
    await message.answer(text="Вы вернулись в главное меню ❤️", reply_markup=button_global_menu)

async def complete_task(message: Message, state: FSMContext):
    user_id = message.from_user.id
    task_read = get_tasks(user_id)
    hard_list = get_hard(user_id)
    
    if not task_read:
        await message.answer(text="Список задач пуст 😦", reply_markup=button_complete_and_comeback)
        return
    
    task_text = ""
    for i, (task, hard) in enumerate(zip((task_read, hard_list), 1)):
        task_text += f"Задача: {i}. {task}. \nСложность: {hard.lower()}\n"
    
    await message.answer(text=f"Вы молодец 😍! А теперь выберете задачу которую вам удалось решить 🤗: \n{task_text}", reply_markup=button_complete_delete_and_comeback)
    await state.set_state(Task_Complete.complete_task_class)

async def number_complete(message: Message, state: FSMContext):
    user_id = message.from_user.id
    task_read = get_tasks(user_id)
    task_number = int(message.text)
    
    if 1 <= task_number <= len(task_read):
        complete_task_num = task_read.pop(task_number - 1)
        
        hard_list = get_hard(user_id)
        if task_number - 1 < len(hard_list):
            hard_list.pop(task_number - 1)
        
        
        save_tasks(user_id, task_read, hard_list)
        update_stata(user_id, complete_task=1)
        
        await message.answer(text=f"Вам удалось решить задачу №{task_number} ({complete_task_num}), Поздравляю 🤗!", reply_markup=button_complete_delete_and_comeback)
        await state.clear()
    else:
        await message.answer(text="Задачи с таким номером нет 😦", reply_markup=button_complete_delete_and_comeback)
    
    stats = get_stata_tasks(user_id)
    achivk = int(stats["score_complete_task"])
    aim_achivk = int(stats["aim_task"])
    if achivk == aim_achivk and aim_achivk > 0:
        await message.answer(text=f"Молодец ты выполнили свою цель 🎉\nРовно {aim_achivk}/{achivk}! Так держать ❤️!")

async def delete_task(message: Message, state: FSMContext):
    user_id = message.from_user.id
    task_read = get_tasks(user_id)
    hard_list = get_hard(user_id)
    
    task_text = ""
    
    for i, (text, hard) in enumerate(zip(task_read,hard_list), 1):
        task_text += f"Задача: {i}. {text}. \nСложность: {hard.lower()}\n"
    
    if not task_read:
        await message.answer(text="Список задач пуст 📭", reply_markup=button_complete_and_comeback)
        return
    
    await message.answer(text=f"Если вы хотите удалить задачу 💀, напишите ее номер(вы можете вписать № только 1 задачи 😔):\n{task_text}", reply_markup=button_complete_delete_and_comeback)
    await state.set_state(Task_Delete.delete_task_class)
    
async def number_delete(message: Message, state: FSMContext):
    user_id = message.from_user.id
    task_read = get_tasks(user_id)
    task_number = int(message.text)
    
    if message.text == "Вернуться назад ⬅️":
        await message.answer(reply_markup=button_complete_delete_and_comeback)    
        await state.clear()
        return
     
    if 1 <= task_number <= len(task_read):
        delete_task_num = task_read.pop(task_number - 1)
        hard_list = get_hard(user_id)
        
        if task_number -1 < len(hard_list):
            hard_list.pop(task_number - 1)
        
        save_tasks(user_id, task_read, hard_list)
        update_stata(user_id, delete_task= 1)

        await message.answer(f"Задача №{task_number} удалена({delete_task_num}) 👻", reply_markup=button_complete_delete_and_comeback)
        await state.clear()
    else:
        await message.answer("Такой задачи нет 😦", reply_markup=button_complete_delete_and_comeback)

async def new_aim(message: Message, state: FSMContext):
    await message.answer(text="Введите цель по задачам в сутки 😁: ", reply_markup=button_comeback)
    await state.set_state(Aim_tasks_for_user.aim_task_for_us)

async def profil(message: Message):
    user_id = message.from_user.id
    stats = get_stata_tasks(user_id)
    complete = stats['score_complete_task']
    delete = stats['score_delete_task']
    aim_task = stats['aim_task']

    if complete >= 100:
        oneh_task_complete = "🏆 100 метров над уровнем моря! ✅"
    else:
        oneh_task_complete = f"100 метров над уровнем моря! {complete}/100"
    
    if complete >= 10:
        ten_task_complete = "✨ Начало положено! ✅"
    else:
        ten_task_complete = f"Начало положено! {complete}/10"
    
    if complete >= 50:
        five_task_complete = "☁️ Все ближе к небу! ✅"
    else:
        five_task_complete = f"Все ближе к небу! {complete}/50"
                
    await message.answer(text=f"""Кол-во выполненых задач: {complete}🏆
                         \nКол-во удаленных задач: {delete}❌
                         \nЦель выполненных задач: {complete}/{aim_task}🎯
                         \nДостижения 🏆:
                         \n {ten_task_complete}
                         \n {five_task_complete}
                         \n {oneh_task_complete}
                         """, reply_markup=button_profil) 
       
async def aim_profil(message: Message, state: FSMContext):
    user_id = message.from_user.id
    task_num_complete = int(message.text)
    if 0 < task_num_complete:
        update_stata(user_id, aim= task_num_complete)
        await message.answer(text=f"Теперь ваша ежедневная цель: {task_num_complete} задач 😯",)
        await state.clear()
        await profil(message)
    else:
        await message.answer(text="Вы ввели неподходящее число 👻")