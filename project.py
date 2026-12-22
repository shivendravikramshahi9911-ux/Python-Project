import json
from datetime import date


def add_task(tasks, title, subject, priority, deadline):
    """Add a new task to the task list."""
    title = title.strip()
    subject = subject.strip()
    priority = priority.capitalize()

    if not title or not subject:
        raise ValueError("Title and subject cannot be empty.")

    if priority not in ["High", "Medium", "Low"]:
        raise ValueError("Priority must be High, Medium, or Low.")

    try:
        date.fromisoformat(deadline)
    except ValueError:
        raise ValueError("Deadline must use YYYY-MM-DD format.")

    task_id = max((task["id"] for task in tasks), default=0) + 1

    task = {
        "id": task_id,
        "title": title,
        "subject": subject,
        "priority": priority,
        "deadline": deadline,
        "completed": False
    }

    tasks.append(task)
    return task


def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks found.")
        return

    print("\n========== YOUR TASKS ==========")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        print(f"\nID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Subject: {task['subject']}")
        print(f"Priority: {task['priority']}")
        print(f"Deadline: {task['deadline']}")
        print(f"Status: {status}")

    print("\n================================")


def delete_task(tasks, task_id):
    """Delete a task using its ID."""
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True

    return False


def complete_task(tasks, task_id):
    """Mark a task as completed."""
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True

    return False


def calculate_progress(tasks):
    """Return the percentage of completed tasks."""
    if not tasks:
        return 0

    completed = sum(1 for task in tasks if task["completed"])
    return round((completed / len(tasks)) * 100, 2)


def save_tasks(tasks, filename="tasks.json"):
    """Save tasks to a JSON file."""
    with open(filename, "w") as file:
        json.dump(tasks, file, indent=4)


def load_tasks(filename="tasks.json"):
    """Load tasks from a JSON file."""
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def main():
    tasks = load_tasks()

    while True:
        print("\n================================")
        print("         WELCOME TO STUDYFLOW")
        print("================================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. View Progress")
        print("6. Exit")

        choice = input("\nEnter your choice: ").strip()

        try:
            if choice == "1":
                title = input("Task title: ")
                subject = input("Subject: ")
                priority = input("Priority (High/Medium/Low): ")
                deadline = input("Deadline (YYYY-MM-DD): ")

                task = add_task(tasks, title, subject, priority, deadline)
                save_tasks(tasks)
                print(f"\nTask added successfully! Task ID: {task['id']}")

            elif choice == "2":
                view_tasks(tasks)

            elif choice == "3":
                task_id = int(input("Enter task ID to complete: "))
                if complete_task(tasks, task_id):
                    save_tasks(tasks)
                    print("Task marked as completed!")
                else:
                    print("Task ID not found.")

            elif choice == "4":
                task_id = int(input("Enter task ID to delete: "))
                if delete_task(tasks, task_id):
                    save_tasks(tasks)
                    print("Task deleted successfully!")
                else:
                    print("Task ID not found.")

            elif choice == "5":
                progress = calculate_progress(tasks)
                print(f"\nYour study progress: {progress}%")
                print(f"Completed tasks: {sum(t['completed'] for t in tasks)}")
                print(f"Total tasks: {len(tasks)}")

            elif choice == "6":
                save_tasks(tasks)
                print("\nThank you for using StudyFlow. Goodbye!")
                break

            else:
                print("Invalid choice. Please enter a number from 1 to 6.")

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
