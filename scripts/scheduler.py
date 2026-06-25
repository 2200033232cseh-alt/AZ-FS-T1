from apscheduler.schedulers.blocking import BlockingScheduler
import os

scheduler = BlockingScheduler()

scheduler.add_job(
    lambda: os.system('python3 main.py'),
    trigger='interval',
    hours=24
)

print("Scheduler started...")

scheduler.start()