# to-do-list
task=[]
print("welcome to do list")
num_task=int(input("how many task you want to add="))
for i in range(1,num_task+1):
    task_name=input(f"enter task {i}=")
    task.append(task_name)

print(f"today's task are:\n{task}")
check=(input("do you want to uptade task(y/n)="))
if check.upper()=="Y":
    while True:
        update=int(input("enter\n 1.to add\n 2.update\n 3.delet\n 4.view\n 5.exit\n "))
        if update==1:
            add=input("enter task you want to add=")
            task.append(add)
            print(f"your task{add} successfully..")
        
        elif update==2:
            change=input("enter task you want to replace=")
            if change in task:
                new_task=input("enter new task you want to add =")
                ind=task.index(change)
                task[ind]=new_task
            print("your task has been updated")
        elif update==3:
            delet=input("enter task you want to delet=")
            if delet in task:
                ind=task.index(delet)
                del task[ind]
            print(f"your task {delet} has been deleted successfully")
        elif update==4:
            print(task)
        elif update==5:
            print("thanks for use")
            break
        else:
            print("your enter number is not valid")



