from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from database import get_all_users

scheduler = AsyncIOScheduler()

async def mailing(bot):
    users = get_all_users()
    message_text = "Может у вас появилась пара новых задач?\nВремя записать их!"
    
    for user_id in users:
        try:
            await bot.send_message(chat_id=user_id, text=message_text)
        except Exception as e:
            print(f"Ошибка отправки пользователю{user_id}: {e}")

def start_mailing(bot):
    scheduler.add_job(
        mailing,
        CronTrigger(hour=14, minute=0),
        args=[bot],
        id='daily_notification'

    )
    
    scheduler.start()
    print("Планировщик запущен")