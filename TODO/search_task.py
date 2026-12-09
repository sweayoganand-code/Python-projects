from TODO.tasks import tasks

def search_task():
    search_name = input("Enter the task Name:")

    found = False

    for i, task in enumerate(tasks,start=1):

        if search_name.lower() in task["name"].lower():
            print("\n Enter Task ID:",i)
            print("Task_name:",task["name"])
            print("Task_description:",task["description"])
            print("status:",task["status"])

            found = True
    if found == False:
        print("Task not Found")
