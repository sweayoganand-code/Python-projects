from TODO.tasks import tasks

def delete_task():
    task_id= int(input("Enter ID to delete:"))
    
    if task_id >=1 and task_id <= len(tasks):
        tasks.pop(task_id -1)

        print("The task deleted successfully!")
    else:
        print("Invalid ID") 