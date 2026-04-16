import schedule
import time
from main import main

def job():
    print("🚀 Running Data Quality Check...")
    main()
    print("✅ Completed!")

schedule.every(1).minutes.do(job)
print("⏳ Scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(60)