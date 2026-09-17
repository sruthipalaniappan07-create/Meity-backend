import os
import shutil

def create_file(filename):
    with open(filename, "w") as file:
        file.write("")
    print("File created successfully.")

def create_directory(dirname):
    os.makedirs(dirname, exist_ok=True)
    print("Directory created successfully.")

def rename_file(old_name, new_name):
    os.rename(old_name, new_name)
    print("File renamed successfully.")

def copy_file(source, destination):
    shutil.copy(source, destination)
    print("File copied successfully.")

def move_file(source, destination):
    shutil.move(source, destination)
    print("File moved successfully.")

def delete_file(filename):
    os.remove(filename)
    print("File deleted successfully.")

def list_files(dirname="."):
    print("Files and directories:")
    for item in os.listdir(dirname):
        print(item)

while True:
    print("\n1. Create File")
    print("2. Create Directory")
    print("3. Rename File")
    print("4. Copy File")
    print("5. Move File")
    print("6. Delete File")
    print("7. List Files")
    print("8. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            create_file(input("Enter filename: "))

        elif choice == "2":
            create_directory(input("Enter directory name: "))

        elif choice == "3":
            old_name = input("Enter old filename: ")
            new_name = input("Enter new filename: ")
            rename_file(old_name, new_name)

        elif choice == "4":
            source = input("Enter source filename: ")
            destination = input("Enter destination: ")
            copy_file(source, destination)

        elif choice == "5":
            source = input("Enter source filename: ")
            destination = input("Enter destination: ")
            move_file(source, destination)

        elif choice == "6":
            delete_file(input("Enter filename: "))

        elif choice == "7":
            list_files()

        elif choice == "8":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")

    except FileNotFoundError:
        print("File or directory not found.")

    except Exception as e:
        print("Error:", e)
