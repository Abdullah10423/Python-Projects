tasks=[]
def show_tasks():
    if not tasks:
        print("no tasks available")
    else:
        print("to do list")
        for i,task in enumerate(tasks,start=1):
            status="completed" if task["done"] else "incomplete"
            print(f"{i}. [{status}] {task['title']}")
while True:
    print("To DO List Manager")
    print("1.view tasks")
    print("2.add task")
    print("3.delete task")
    print("4.exit")
    
    choice=input("enter your choice 1-4: ")
    if choice=="1":
        print(show_tasks)
    elif choice=="2":
        title=input("enter task: ")
        tasks.append({"title":title, "done":False})
        print("tasks added successfully")
    elif choice=="3":
        task=input("enter a task to delete: ")
        if task in tasks:
            tasks.remove(task)
            print("task removed")
        else:
            print("task not found")
    elif choice=="4":
        print("Goodbye")
        break
    else:
        print("invalid choice")