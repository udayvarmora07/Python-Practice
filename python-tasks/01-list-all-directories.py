import os

files = os.listdir("/home/uday/week-1-code")

for file in files:
    if os.path.isdir(os.path.join("/home/uday/week-1-code", file)):
        print(f"Dir: {file}")
    else:
        print(f"file: {file}")