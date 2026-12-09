
import json
from TODO.tasks import tasks

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            data = json.load(file)

            tasks.clear()
            tasks.extend(data)

        print("Tasks loaded successfully!")

    except FileNotFoundError:
        print("No saved tasks found. Starting fresh!")

    except json.JSONDecodeError:
        print("JSON file is empty or invalid.")
