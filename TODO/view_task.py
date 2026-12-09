from TODO.tasks import tasks

def view_task():
    if len(tasks)==0:
        print("No available task")
    else:
        for i,task in enumerate(tasks,start=1):
          print("\n Task ID:",i)
          print("Name:",task["name"])
          print("Description:",task["description"])
          print("Status:",task["status"])
          