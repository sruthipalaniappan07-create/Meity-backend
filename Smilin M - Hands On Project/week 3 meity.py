class TaskRepository:

    def __init__(self):
        self.tasks = []

    def save(self, task):
        self.tasks.append(task)

    def get_all(self):
        return self.tasks

    def delete(self, title):
        self.tasks = [task for task in self.tasks if task["title"] != title]


class TaskService:

    def __init__(self, repository):
        self.repository = repository

    def create_task(self, title):

        if title.strip() == "":
            print("Task title cannot be empty")
            return

        task = {
            "title": title,
            "status": "Pending"
        }

        self.repository.save(task)
        print("Task Added Successfully")

    def view_tasks(self):

        tasks = self.repository.get_all()

        if len(tasks) == 0:
            print("No Tasks Available")
            return

        print("\n----- TASK LIST -----")

        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task['title']} - {task['status']}")

    def delete_task(self, title):

        self.repository.delete(title)
        print("Task Deleted Successfully")


class TaskController:

    def __init__(self, service):
        self.service = service

    def add_task(self):

        title = input("Enter Task Name: ")
        self.service.create_task(title)

    def show_tasks(self):

        self.service.view_tasks()

    def remove_task(self):

        title = input("Enter Task Name to Delete: ")
        self.service.delete_task(title)


# Main Program

repo = TaskRepository()
service = TaskService(repo)
controller = TaskController(service)

while True:

    print("\n========== TASK MANAGEMENT SYSTEM ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        controller.add_task()

    elif choice == "2":
        controller.show_tasks()

    elif choice == "3":
        controller.remove_task()

    elif choice == "4":
        print("Program Ended")
        break

    else:
        print("Invalid Choice")