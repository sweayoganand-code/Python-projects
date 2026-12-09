from TODO.tasks import tasks

def add_task():
    task_name=input("Enter task name:")
    description=input("enter the description:")

    task={
        "name":task_name,
        "description":description,
        "status":"pending"
    }

    tasks.append(task)

    print("Task Added successfully!")