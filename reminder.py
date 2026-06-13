from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()

def reminder_message():
    print("Reminder: Complete your pending tasks.")

scheduler.add_job(reminder_message, 'interval', minutes=60)

scheduler.start()
