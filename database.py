import json

def read_task_file():
    try:
        with open('data.json', 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

def write_task_file(data):
    with open('data.json','w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        
def get_user_data(user_id):
    data = read_task_file()
    user_id_str = str(user_id)
    if user_id_str not in data:
        data[user_id_str] = {
            "tasks": {
                "task": [],
                "hard": []
            },
            "stata": {
                "score_complete_task": 0,
                "score_delete_task": 0,
                "aim_task": 10
            }
        }
        write_task_file(data)
    return data[user_id_str]

def save_user_data(user_id, user_data):
    data = read_task_file()
    data[str(user_id)] = user_data
    write_task_file(data)    
    
def get_tasks(user_id):
    data = get_user_data(user_id)
    return data['tasks']['task']

def get_hard(user_id):
    data = get_user_data(user_id)
    return data['tasks']['hard']

def save_tasks(user_id, tasks_list, hard_list):
    data = get_user_data(user_id)
    data['tasks']['task'] = tasks_list
    data['tasks']['hard'] = hard_list
    save_user_data(user_id, data)

def get_stata_tasks(user_id):
    data = get_user_data(user_id)
    return data['stata']

def update_stata(user_id, complete_task=0, delete_task=0, aim=0):
    data = get_user_data(user_id)
    data['stata']['score_complete_task'] += complete_task
    data['stata']['score_delete_task'] += delete_task
    if aim != 0:
        data['stata']['aim_task'] = aim
    save_user_data(user_id, data)

def get_all_users():
    data = read_task_file()
    users = []
    for key in data.keys():
        try:
            user_id = int(key)
            users.append(user_id)
        except ValueError:
            continue
    return users

def  add_user(user_id):
    get_user_data(user_id)