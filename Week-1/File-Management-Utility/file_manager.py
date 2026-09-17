import os
import shutil

def create_file(filename):
    with open(filename, "w") as file:
        file.write("")

def delete_file(filename):
    if os.path.exists(filename):
        os.remove(filename)
        print("File deleted successfully")
    else:
        print("File not found")

def copy_file(source, destination):
    shutil.copy(source, destination)
    print("File copied successfully")

def move_file(source, destination):
    shutil.move(source, destination)
    print("File moved successfully")

def list_files(path="."):
    files = os.listdir(path)
    for file in files:
        print(file)

create_file("sample.txt")
list_files()
