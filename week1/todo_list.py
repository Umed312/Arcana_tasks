tasks=[]
def add_task():
    title=input("Enter your task tittle :")
    task={
        "title":title,
        'done':False
    }
    tasks.append(task)
    print("task added ")

def view_task():
    if len(tasks)==0:
        print("There is no task is available ")
    else:
        print("\n your task")
        
        for index, task in enumerate(tasks):
            status="True" if task["done"] else"False"
            print(index + 1, task["title"], status)

def mark_completed():
    view_task()
    number=int(input("complete which task number :"))
    if number>0 and number<=len(tasks):
        tasks[number-1]['done']="True"
        print("task is completed ")
    else:
        print("Ivalid input")


def delete_task():
    view_task()
    number=int(input("Enter the task number which you delete:"))
    if number>0 and number<=len(tasks):
        tasks.pop(number-1)
        print("task deleted")
    else:
        print("Invalid number ")

def main():
    
    
    while True:
        
        
     print("\n*** TO DO LIST *** ")
     print("1. ADD TASK ")
     print("2. VIEW TASK ")
     print("3. MARK COMPLETE ")
     print("4. DELETE TASK ")
     print("5. Exit")
     choice = input("Choose option : ")
     if choice=="1":
         add_task()
     elif choice =="2":
         view_task()
     elif choice=="3":
         mark_completed()
     elif choice=="4":
         delete_task()
     elif choice=="5":
         print("Good by ")
         break
     else:
         print("Invalid option ")



main()

    
    
    

        
      
