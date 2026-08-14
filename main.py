tasks = []

tasks_per_page = 10

def load_all_tasks():
    with open("tasks.txt", "r") as f:
        raw_tasks = f.readlines()
        for raw_task in raw_tasks:
            title, status = raw_task.split(" | ")
            tasks.append({
                "title": title,
                "status": status
            })

def save_all_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(f"{task["title"]} | {task["status"]}")

def display_main_menu():
    print("1) Add task")
    print("2) View and manage all tasks")
    print("3) Exit")

def display_tasks(page):
    print("\n")
    sliced_tasks = tasks[tasks_per_page*(page-1) : tasks_per_page*page]
    for i, task in enumerate(sliced_tasks):
        print(f"{i+1 + ((page-1) * tasks_per_page)}) {task["title"]} - {task["status"]}")


def add_task(title):
    tasks.append({
        "title": title,
        "status": False
    })
    save_all_tasks()

def input_task():
    print("\n")
    task_title = input("Enter task title: ")
    add_task(task_title)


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


    