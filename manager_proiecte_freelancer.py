import json
import os
from datetime import datetime

DATA_FILE = "freelancer_projects.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def save_data(projects):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(projects, f, indent=4, ensure_ascii=False)


def add_project(projects):
    print("\n=== Add New Project ===")
    name = input("Project name: ")
    client = input("Client name: ")

    try:
        price = float(input("Project price (€): "))
    except ValueError:
        print("Invalid price! Project not added.")
        return

    deadline = input("Deadline (YYYY-MM-DD) or leave empty: ")
    if not deadline.strip():
        deadline = "unknown"

    project = {
        "id": len(projects) + 1,
        "name": name,
        "client": client,
        "price": price,
        "status": "in progress",
        "created_at": datetime.now().strftime("%Y-%m-%d"),
        "deadline": deadline,
    }

    projects.append(project)
    save_data(projects)
    print(f"✅ Project '{name}' has been added!\n")


def show_project(project):
    print(f"ID: {project['id']}")
    print(f"  Name: {project['name']}")
    print(f"  Client: {project['client']}")
    print(f"  Price: {project['price']}€")
    print(f"  Status: {project['status']}")
    print(f"  Created at: {project['created_at']}")
    print(f"  Deadline: {project['deadline']}")
    print("-" * 32)


def list_projects(projects, status_filter=None):
    if not projects:
        print("\nNo projects found.\n")
        return

    print("\n=== Project List ===")
    for p in projects:
        if status_filter is None or p["status"] == status_filter:
            show_project(p)


def update_status(projects):
    if not projects:
        print("No projects available.")
        return

    try:
        project_id = int(input("Enter project ID to update status: "))
    except ValueError:
        print("Invalid ID!")
        return

    target = None
    for p in projects:
        if p["id"] == project_id:
            target = p
            break

    if not target:
        print("No project found with this ID.")
        return

    print("\nStatus options:")
    print("1. In progress")
    print("2. Completed")
    print("3. Cancelled")

    option = input("Choose new status (1-3): ")
    if option == "1":
        target["status"] = "in progress"
    elif option == "2":
        target["status"] = "completed"
    elif option == "3":
        target["status"] = "cancelled"
    else:
        print("Invalid option! Status not updated.")
        return

    save_data(projects)
    print("✅ Status updated successfully!\n")


def delete_project(projects):
    if not projects:
        print("No projects to delete.")
        return projects

    try:
        project_id = int(input("Enter project ID to delete: "))
    except ValueError:
        print("Invalid ID!")
        return projects

    new_list = [p for p in projects if p["id"] != project_id]

    if len(new_list) == len(projects):
        print("No project found with that ID.")
        return projects

    # Re-index IDs
    for i, p in enumerate(new_list, start=1):
        p["id"] = i

    save_data(new_list)
    print("🗑 Project deleted successfully!\n")
    return new_list


def statistics(projects):
    if not projects:
        print("\nNo data available for statistics.\n")
        return

    total = len(projects)
    completed = [p for p in projects if p["status"] == "completed"]
    in_progress = [p for p in projects if p["status"] == "in progress"]

    earned = sum(p["price"] for p in completed)
    potential = sum(p["price"] for p in in_progress)

    print("\n=== Freelancer Statistics ===")
    print(f"Total projects: {total}")
    print(f"Completed: {len(completed)}")
    print(f"In progress: {len(in_progress)}")
    print(f"Earned revenue: {earned:.2f}€")
    print(f"Potential revenue: {potential:.2f}€")
    print("==============================\n")


def menu():
    projects = load_data()

    while True:
        print("=== FREELANCER PROJECT MANAGER ===")
        print("1. Add new project")
        print("2. Show all projects")
        print("3. Show projects in progress")
        print("4. Show completed projects")
        print("5. Update project status")
        print("6. Delete project")
        print("7. Show statistics")
        print("8. Exit")

        option = input("Choose option (1-8): ")

        if option == "1":
            add_project(projects)
        elif option == "2":
            list_projects(projects)
        elif option == "3":
            list_projects(projects, status_filter="in progress")
        elif option == "4":
            list_projects(projects, status_filter="completed")
        elif option == "5":
            update_status(projects)
        elif option == "6":
            projects = delete_project(projects)
        elif option == "7":
            statistics(projects)
        elif option == "8":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid option, try again.\n")


if __name__ == "__main__":
    menu()
