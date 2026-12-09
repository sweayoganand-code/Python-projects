from TODO.tasks import tasks

def update_status():
    task_id = int(input("Enter the Task ID:"))
    if task_id >=1 and task_id <= len(tasks):
        task = tasks[task_id-1]
        
        print("1.Pending")
        print("2.completed")

        choice = input("Select the status:")

        if choice =="1":
            task["status"]= "Pending"
            print("Status Changed to Pending")
        elif choice =="2":
            task["status"]="Completed"
            print("Status Changed to Completed")
        else:
            print("Invalid Choice")
    else:
        print("Invalid ID")