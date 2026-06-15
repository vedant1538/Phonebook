numlist = []         
def add():
    name = input("Enter name: ")
    number = input("Enter number: ")

    contact = {
        "name": name,
        "number": number
    }
                                
    numlist.append(contact)
    print("Contact saved!")

def update():
    name = input("Enter name to update: ")

    for contact in numlist:
        if contact["name"] == name:
            contact["number"] = input("Enter new number: ")
            print("Contact updated!")
            return

    print("Contact not found!")

def delete():
    name = input("Enter name to delete: ")

    for contact in numlist:
        if contact["name"] == name:
            numlist.remove(contact)
            print("Contact deleted!")
            return

    print("Contact not found!")

def view():
    if len(numlist) == 0:
        print("No contacts found!")
    else:
        for contact in numlist:
            print(contact)

def menu():
    print("""
1. Add
2. Update
3. Delete
4. View
5. Exit
""")

while True:
    menu()

    choice = input("Enter choice: ")

    match choice:
        case '1':
            add()
        case '2':
            update()
        case '3':
            delete()
        case '4':
            view()
        case '5':
            print("Program closed")
            break
        case _:
            print("Invalid choice")
