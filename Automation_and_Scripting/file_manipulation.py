# import os
# print(os.getcwd())
# os.chdir('../')
# print(os.getcwd())
# os.chdir('./Automation_and_Scripting')

# path = os.path.join(os.getcwd(), "./file-manipulation")
# os.mkdir(path)

# print(os.getcwd())
# path1 = os.path.join(os.getcwd(), './practice/')
# os.makedirs(path1)
# print(os.path.exists('./practice/practice.py'))
# open("./practice/practice.py", "w")
# print(os.path.exists('./practice/practice.py'))
# # os.rmdir(path)
# # os.rmdir(path1)
# # os.path.getsize('./file_manipulation.py')
# # print(f"{os.path.getsize("./file_manipulation.py")} bytes")
# print(os.getcwd())
# print(f"Listing Dirs and Files: {os.listdir('../')}")

# # os.remove()
import os
import shutil as sh
print(os.stat('./file_manipulation.py'))
path = sh.copytree('./', '../Basic/file_manipulation1/')
# sh.copytree()
# print(os.stat('../Basic/file_manipulation1.py'))
# sh.rmtree('../Basic/file_manipulation1')
# print(sh.which('practice'))
# sh.which()