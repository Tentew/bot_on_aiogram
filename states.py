from aiogram.fsm.state import State, StatesGroup

class Task_Complete(StatesGroup):
    complete_task_class = State()

class Task_Delete(StatesGroup):
    delete_task_class = State()

class Tasks(StatesGroup):
    task_name = State()
    task_hard = State()

class Aim_tasks_for_user(StatesGroup):
    aim_task_for_us = State()
