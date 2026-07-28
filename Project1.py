tasks =[]
print("To Do List Menu")
print("1.Add Task")
print("2.View Task")
print("Type exit to quit")
while True:
    choice = input("Enter choice: ")
    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
    elif choice == "2":
        if(len(tasks))== 0:
           print("No tasks added")
        else:
            print("Your tasks list")
            for i in range (len(tasks)):
             print(i+1,tasks[i])
    elif choice == "exit":
       print("Good Bye!")
       break
    else:
       print("Invalid choice")
    