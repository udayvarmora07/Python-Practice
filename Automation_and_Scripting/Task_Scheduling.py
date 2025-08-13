# import schedule
# import time
from crontab import CronTab

# def greet():
#     print("Hello, Good morning!")

# def send_mail():
#     print(f"mail send at {time.strftime('%H:%M:%S')}")
#     # print("Email sent at:", time.strftime("%H:%M:%S"))

# schedule.every().day.at('18:21').do(send_mail)

# while True:
#     schedule.run_pending()
#     time.sleep(1)

cron = CronTab(user="root")
# job = cron.new(command='python3 /home/uday/Python/Automation_and_Scripting/file_manipulation.py')
job = cron.new(command='/usr/bin/python3 /home/uday/Python/Automation_and_Scripting/file_manipulation.py')
# job = cron.new(command='/usr/bin/python3 /home/uday/Python/Automation_and_Scripting/file_manipulation.py >> /root/cron.log 2>&1')
# job = cron.new(command='python3 ./file_manipulation.py')
# job.setall('15 19 * * *')
job.minute.every(1)
cron.write()