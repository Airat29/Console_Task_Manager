import json

FILE_NAME = "tasks.json"

tasks = []


def load_tasks():
    global tasks
    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []


def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)


def add_task():
    new_task = {
        "title": input("Enter task title: "),
        "description": input("Enter task description: "),
        "completed": False,
    }
    if not new_task["title"].strip() or not new_task["description"].strip():
        print("Title and description cannot be empty.")
        return
    tasks.append(new_task)
    save_tasks()
    print("Task added!")


def show_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Not completed"
        print(f"""
{index}. {task['title']}
    Description: {task['description']}
    Status: {status}
""")


def get_task_index():
    if not tasks:
        print("No tasks yet.")
        return
    show_tasks()
    try:
        index = int(input("Enter the index of the task: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    index -= 1  # Adjust for zero-based index
    return index


def delete_task():
    index = get_task_index()
    if index is None:
        return
    if 0 <= index < len(tasks):
        deleted_task = tasks.pop(index)
        save_tasks()
        print(f"Deleted task: {deleted_task['title']}")
    else:
        print("Invalid index. Please try again.")


def edit_task():
    index = get_task_index()
    if index is None:
        return
    if 0 <= index < len(tasks):
        new_title = input("Enter new title: ")
        new_description = input("Enter new description: ")
        if not new_title.strip() or not new_description.strip():
            print("Title and description cannot be empty.")
            return

        tasks[index]['title'] = new_title
        tasks[index]['description'] = new_description
        save_tasks()
        print("Task edited!")
    else:
        print("Invalid index number.")


def toggle_task():
    index = get_task_index()
    if index is None:
        return
    if 0 <= index < len(tasks):
        tasks[index]['completed'] = not tasks[index]['completed']
        save_tasks()
        print("Task status updated!")
    else:
        print("Invalid index. Please try again.")


def menu():
    while True:
        input_choice = input("""
==== Task Manager ====

1. Add task
2. Show tasks
3. Delete task
4. Edit task
5. Complete / uncomplete task
6. Exit

""")
        if input_choice == "1":
            add_task()
        elif input_choice == "2":
            show_tasks()
        elif input_choice == "3":
            delete_task()
        elif input_choice == "4":
            edit_task()
        elif input_choice == "5":
            toggle_task()
        elif input_choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    load_tasks()
    menu()
