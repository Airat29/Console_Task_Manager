from storage import save_tasks


def add_task(tasks):
    new_task = {
        "title": input("Enter task title: "),
        "description": input("Enter task description: "),
        "completed": False,
    }
    if not new_task["title"].strip() or not new_task["description"].strip():
        print("Title and description cannot be empty.")
        return
    tasks.append(new_task)
    save_tasks(tasks)
    print("Task added!")


def show_tasks(tasks):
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


def get_task_index(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    show_tasks(tasks)
    try:
        index = int(input("Enter the index of the task: "))
    except ValueError:
        print("Please enter a valid number.")
        return
    index -= 1  # Adjust for zero-based index
    return index


def delete_task(tasks):
    index = get_task_index(tasks)
    if index is None:
        return
    if 0 <= index < len(tasks):
        deleted_task = tasks.pop(index)
        save_tasks(tasks)
        print(f"Deleted task: {deleted_task['title']}")
    else:
        print("Invalid index. Please try again.")


def edit_task(tasks):
    index = get_task_index(tasks)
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
        save_tasks(tasks)
        print("Task edited!")
    else:
        print("Invalid index number.")


def toggle_task(tasks):
    index = get_task_index(tasks)
    if index is None:
        return
    if 0 <= index < len(tasks):
        tasks[index]['completed'] = not tasks[index]['completed']
        save_tasks(tasks)
        print("Task status updated!")
    else:
        print("Invalid index. Please try again.")
