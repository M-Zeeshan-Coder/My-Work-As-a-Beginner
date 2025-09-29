task =[]
while True:
    print("What you want  add,show,del,exit just write your choice:")
    choice = input("Enter user choice: ")
    if choice == "add":
        newTask =input("Enter value to add:")
        task.append(newTask)
        print("The value is added", newTask)
    
    elif choice == "show":
        if len(task) == 0:
            print("No Value yet")
        else:
            for i in range(len(task)):
                print(i+1,task[i])
    
    elif choice == "del":
        if len(task) == 0:
            print("No Value yet")
        else:
            for i in range(len(task)):
                print(i+1,task[i])
            num =int(input("Enter number you want to delete: "))
            if num >= 1 and num <= len(task):
                removed = task.pop(num-1)
                print("Deleted:", removed)
                print("Updated list after del :",task)
    elif choice == "exit":
        for i in range(len(task)):
                print(i+1,task[i])
                
        break
    else:
        print("Invalid Arguments ")


