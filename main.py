tasks = []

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
    with open("tasks.txt", "a") as f:
        for task in tasks:
            f.write(f"{task["title"]} | {task["status"]}")

def display_main_menu():
    print("1) Add task")
    print("2) View and manage all tasks")
    print("3) Save tasks")
    print("4) Exit")

program_running = True

while program_running:
    print("Welcome to Personal Task manager")

    display_main_menu()
    choice = int(input("Enter your choice: "))

    if choice == 4:
        save_all_tasks()
        program_running = False


    