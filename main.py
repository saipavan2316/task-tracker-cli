import sys

from services.task_service import (
    add_task,
    update_task,
    delete_task,
    mark_done,
    mark_in_progress,
    list_tasks
)


def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <command>")
        return

    command = sys.argv[1]

    if command == "add":
        if len(sys.argv) < 3:
            print("Missing description")
            return
        add_task(sys.argv[2])

    elif command == "update":
        update_task(int(sys.argv[2]), sys.argv[3])

    elif command == "delete":
        delete_task(int(sys.argv[2]))

    elif command == "mark-done":
        mark_done(int(sys.argv[2]))

    elif command == "mark-in-progress":
        mark_in_progress(int(sys.argv[2]))

    elif command == "list":
        if len(sys.argv) == 2:
            list_tasks()
        else:
            list_tasks(sys.argv[2])

    else:
        print("Invalid command")


if __name__ == "__main__":
    main()