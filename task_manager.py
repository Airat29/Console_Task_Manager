from tasks import add_task, show_tasks, delete_task, edit_task, toggle_task
from storage import load_tasks

tasks = load_tasks()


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
            add_task(tasks)
        elif input_choice == "2":
            show_tasks(tasks)
        elif input_choice == "3":
            delete_task(tasks)
        elif input_choice == "4":
            edit_task(tasks)
        elif input_choice == "5":
            toggle_task(tasks)
        elif input_choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    menu()
