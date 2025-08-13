# import os

# os.makedirs("abcd")
# open("abcd/Readme.md", "w").close()
# print("Readme file created!")

# ----------------------------------------------------------

# import shutil

# total, used, free = shutil.disk_usage("/")
# print(f"Total: {total // 2**30}, Used: {used // 2**30}, free: {free // 2**30}")

# -------------------------------------------------

# import psutil

# print(f"cpu: {psutil.cpu_percent(interval=1)}%")

# ---------------------------------------------------------

import paramiko

ssh = paramiko.SSHClient()
ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect(hostname="13.203.66.4", username="ubuntu", key_filename="/home/uday/Downloads/test-ec2-rsa.pem")

stdin, stdout, stderr = ssh.exec_command("sudo cat /var/www/html/index.html")
print(f"output: {stdout.read().decode()}")
ssh.close()