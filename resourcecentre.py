# ============================================================
# Resource Centre System
# ============================================================

cameras = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
laptops = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]

def print_header(message):
    print("")
    print("==============================================")

    print(message)
    print("==============================================")

def count_available(items):
    count = 0 
    for item in items:
        if item[2] == "Yes":
            count = count + 1
    return count

def menu():
    choice = -1
    # valid choices are 0 to 5 (0 = Quit)
    while not MENU_MIN <= choice <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")
        choice = int(input("Enter your choice >"))
        if not 0 <= choice <= 5:
            print("Invalid choice, please enter again.\n")
    return choice

MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

def go():
    x = menu()
    while x != 0:

        if x == 1:
            print("")
            print("==============================================")
            print("Add an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == 1:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                cameras.append([tag, desc, "Yes", ""])
                print("Digital camera added.")
            elif item_type == 2:
                tag = input("Enter asset tag >")
                desc = input("Enter description >")
                laptops.append([tag, desc, "Yes", ""])
                print("Laptop added.")
            else:
                print("Invalid item type.")

        elif x == 2:
            print("")
            print("==============================================")
            print("Display available items")
            print("==============================================")
            for i in cameras:
                if i[2] == "Yes":
                    print(i[0], i[1])
            for i in laptops:
                if i[2] == "Yes":
                    print(i[0], i[1])

        elif x == 3:
            print("")
            print("==============================================")
            print("Loan an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == 1:
                for i in cameras:
                    if i[2] == "Yes":
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                for i in cameras:
                    if i[0] == tag:
                        if i[2] == "Yes":
                            i[2] = "No"
                            i[3] = due_date
                            print("Camera", tag, "loaned out.")
            elif item_type == 2:
                for i in laptops:
                    if i[2] == "Yes":
                        print(i[0], i[1])
                tag = input("Enter asset tag >")
                due_date = input("Enter due date >")
                for i in laptops:
                    if i[0] == tag:
                        if i[2] == "Yes":
                            i[2] = "No"
                            i[3] = due_date
                            print("Laptop", tag, "loaned out.")
            else:
                print("Invalid item type.")

        elif x == 4:
            print("")
            print("==============================================")
            print("Return an item")
            print("==============================================")
            print("\nItem types:")
            print("1. Digital Camera")
            print("2. Laptop")
            item_type = int(input("Enter option to select item type >"))
            if item_type == 1:
                tag = input("Enter asset tag >")
                for i in cameras:
                    if i[0] == tag:
                        i[2] = "Yes"
                        i[3] = ""
                        print("Camera", tag, "returned.")
            elif item_type == 2:
                tag = input("Enter asset tag >")
                for i in laptops:
                    if i[0] == tag:
                        i[2] = "Yes"
                        i[3] = ""
                        print("Laptop", tag, "returned.")
            else:
                print("Invalid item type.")
        elif x == 5:
            print("Cameras available:", count_available(cameras))
            print("Laptops available:", count_available(laptops))

        else:
            print("Invalid choice.")

        x = menu()

    print("Good bye.")


go()
