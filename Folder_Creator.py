import os
import time

os.chdir(r"C:\Users\pc\Desktop")

print("Welcome to the folder creator.")
print("Enter the name of the folder you want to create:")
folder_name = input()
print("Creating folder.")
time.sleep(0.5)
print("Creating folder..")
time.sleep(0.5)
print("Creating folder...")
time.sleep(0.5)
os.mkdir(folder_name)
print("Folder created!")
time.sleep(5.0)