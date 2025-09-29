from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

button_profil = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Изменить цель 🎯")],
    [KeyboardButton(text = "Вернуться назад ⬅️")]
],
                                    resize_keyboard=True)

button_global_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text = "Добавить задачу 📝"),KeyboardButton(text="Все задачи 📋")],
    [KeyboardButton(text="Профиль 📙")],
],
                                    resize_keyboard=True)

button_complete_and_comeback = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text = "Добавить задачу 📝")],
    [KeyboardButton(text = "Вернуться назад ⬅️")]
],
                                      resize_keyboard=True)

button_complete_delete_and_comeback = ReplyKeyboardMarkup(keyboard= [
    [KeyboardButton(text="Задача выполнена ✅"), KeyboardButton(text="Удалить задачу ❌")],
    [KeyboardButton(text="Вернуться назад ⬅️")],
],
                                    resize_keyboard=True)

button_hard = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Высокая 🔥"), KeyboardButton(text="Средняя ❄️")],
    [KeyboardButton(text="Легкая ☀️"), KeyboardButton(text="Без сложности ☁️")],
    [KeyboardButton(text="Вернуться назад ⬅️")]
],
                                  resize_keyboard=True)

button_comeback = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Вернуться назад ⬅️")]
], 
                                    resize_keyboard=True)