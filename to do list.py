#todo list
lst=[]
class to_do_list():
    #def  __init__(self):
        # task=int(input("enter your level:1.add task 2.view task 3.remove task 4.incomplete tasks 5.Exit"))
         #if task==1:
             #self.add_tasks()
         def add_tasks(self):
             a=input("enter your task")
             b=input("enter 2nd task")
             c=input("enter your third task")
             d=input("enter your fourth task")
             lst.extend([a,b,c,d])
             print(lst)
             print("tasks added succesfully")
         def  view_task(self):
            if not lst:
                print("no items in list")
            for i,items  in enumerate(lst,start=1):
                print(items,i)
         def remove_task(self):
             x=input("enter your remove item")
             if x in lst:
                 lst.remove(x)
                 print(lst)
             else:
                print("x not in list")
         def incomplete_tasks(self):
            y=input("enter your 1 incomplete  tasks")
            z=input("enter your 2 incomplte task")
            if y in lst:
                print(y,"is incompltete tasks")
            if z in lst:
                print(z,"is incompltete tasks")     
            else:
                print("not in list")
         def Exit(self):
           print("____________________________________the End______________________________________________")
c=to_do_list()
while True:
    task=int(input("enter your level:1.add task 2.add task 3.remove task 4.incomplete tasks 5.Exit"))
    if task==1:
        c.add_tasks()
    if task==2:
        c.view_task()
    if task==3:
        c.remove_task()
    if task==4:
        c.incomplete_tasks()
    if task==5:
        c.Exit()
        break

