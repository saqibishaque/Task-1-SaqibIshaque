To_Do_List = ["Finish Python assignment", "Study discrete structures"]

def Display():
    if len(To_Do_List) == 0:
        print("List is empty\n")
        return
    for i in range(len(To_Do_List)):
        print(i + 1, "-", To_Do_List[i])
    print()

def Add():
    temp = input("Write the task you want to add: ")
    To_Do_List.append(temp)
    print("\nUpdated List:")
    Display()

def Delete():
    temp = input("What task you want to delete: ")
    try:
        To_Do_List.remove(temp)
        print("\nUpdated List:")
        Display()
    except:
        print("Task not found in list\n")

while True:
    print("--- To Do List ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Delete task")
    print("4. Exit")

    User_choice = input("Your Choice: ")
    print()

    if User_choice == "1":
        Display()
    elif User_choice == "2":
        Add()
    elif User_choice == "3":
        Delete()
    elif User_choice == "4":
        print("Goodbye")
        break
    else:
        print("Invalid choice, try again\n")
