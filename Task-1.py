To_Do_List = [
    {"id": 1, "task": "Finish Python assignment"},
    {"id": 2, "task": "Study discrete structures"}
]

def Display():
    if len(To_Do_List) == 0:
        print("List is empty\n")
        return
    for i, item in enumerate(To_Do_List, 1):
        print(i, "-", f"[ID: {item['id']}]", item["task"])
    print()

def Add():
    temp = input("Write the task you want to add: ")
    new_id = len(To_Do_List) + 1
    To_Do_List.append({"id": new_id, "task": temp})
    print("\nUpdated List:")
    Display()

def Delete():
    temp = input("What task you want to delete: ")
    found = False
    for item in To_Do_List:
        if item["task"] == temp:
            To_Do_List.remove(item)
            found = True
            print("\nUpdated List:")
            Display()
            break
    if not found:
        print("Task not found in list\n")

def main():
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

if __name__ == "__main__":
    main()
