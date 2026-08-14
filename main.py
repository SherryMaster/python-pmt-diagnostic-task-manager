tasks = []

tasks_per_page = 10

def load_all_tasks():
    with open("tasks.txt", "r") as f:
        raw_tasks = f.readlines()
        for raw_task in raw_tasks:
            if "|" in raw_task:
                title, status = raw_task.replace("\n", "").split(" | ")
                tasks.append({
                    "title": title,
                    "status": "Completed" if status == "Completed" else "Incomplete" if status == "Incomplete" else "Undefined"
                })

def save_all_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(f"{task["title"]} | {task["status"]}\n")

def display_main_menu():
    print("1) Add task")
    print("2) View and manage all tasks")
    print("3) Exit")

def display_tasks(page):
    print("\n")
    sliced_tasks = tasks[tasks_per_page*(page-1) : tasks_per_page*page]
    for i, task in enumerate(sliced_tasks):
        print(f"{i+1 + ((page-1) * tasks_per_page)}) {task["title"]} - {task["status"]}")

    print("\n")
    print("a) next page")
    print("b) previous page")
    print("c) go back to main menu")

    choice = input("Enter your option: ")

    if choice == "a":
        display_tasks(page + 1)
    elif choice == "b":
        display_tasks(page - 1)
    elif choice == "c":
        return

    if choice.isdigit():
        task_index = int(choice) - 1
        if task_index < len(tasks):
            manage_task(task_index)
        else:
            print("Invalid task index")


def add_task(title):
    tasks.append({
        "title": title,
        "status": "Incomplete"
    })
    save_all_tasks()

def input_task():
    print("\n")
    task_title = input("Enter task title: ")
    add_task(task_title)

def update_task_title(task_index, title):
    tasks[task_index]["title"] = title
    save_all_tasks()

def update_task_status(task_index, status):
    tasks[task_index]["status"] = status
    save_all_tasks()

def manage_task(task_index):
    print("\n")
    print(f"Task: {tasks[task_index]["title"]}")
    print(f"Status: {tasks[task_index]["status"]}")
    print("\n")
    print("1) Update task title")
    print("2) Update task status")
    print("3) go back to list")

    choice = int(input("Enter your option: "))

    if choice == 1:
        print("\n")
        new_title = input("Enter new title for this task: ")
        update_task_title(task_index, new_title)
    elif choice == 2:
        print("\n")
        print("Select new status:")
        print("1) Incomplete")
        print("2) Completed")

        new_status_choice = int(input("Select new status for this task: "))

        update_task_status(task_index, "Completed" if new_status_choice == 2 else "Incomplete")

    elif choice == 3:
        pass

program_running = True

load_all_tasks()

while program_running:
    print("\n------------------\n")
    print("Welcome to Personal Task manager")

    display_main_menu()
    choice = int(input("Enter your choice: "))

    if choice == 1:
        input_task()
    elif choice == 2:
        display_tasks(1)
    elif choice == 3:
        save_all_tasks()
        program_running = False


    