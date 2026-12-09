from TODO.tasks import tasks

def update_task():
    task_id=int(input("enter task ID:"))

    if task_id >=1 and task_id<= len(tasks):
        task = tasks[task_id -1]

        new_name =input("Enter the new_task:")
        new_description = input("Enter the new_description:")

        task["name"] = new_name
        task["description"] = new_description
      
        print("Task Uploaded Successfully!")

    else:
        print("Invalid Task ID")
