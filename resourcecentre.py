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

def add_item():
    print_header("ADD ITEM")
    item_type = int(input("Enter type (1 = Camera, 2 = Laptop) >"))
    asset_id = input("Enter Asset ID >").strip()
    name = input("Enter item name >").strip()
    if item_type == TYPE_CAMERA:
        cameras.append([asset_id, name, AVAILABLE, ""])
        print("Camera added.")
    elif item_type == TYPE_LAPTOP:
        laptops.append([asset_id, name, AVAILABLE, ""])
        print("Laptop added.")
    else:
        print("Invalid item type.")
def display_items():
    print_header("AVAILABLE ITEMS")
    print("Cameras:")
    for item in cameras:
        if item[2] == AVAILABLE:
            print(f"  {item[0]} - {item[1]}")
    print("Laptops:")
    for item in laptops:
        if item[2] == AVAILABLE:
            print(f"  {item[0]} - {item[1]}")
def loan_item():
    print_header("LOAN ITEM")
    asset_id = input("Enter Asset ID to loan >").strip()
    borrower = input("Enter borrower name >").strip()
    for item in cameras + laptops:
        if item[0] == asset_id:
            if item[2] == AVAILABLE:
                item[2] = LOANED
                item[3] = borrower
                print(f"Loaned {item[1]} to {borrower}.")
            else:
                print(f"{item[1]} is already on loan to {item[3]}.")
            return
    print("Item not found.")

def return_item():
    print_header("RETURN ITEM")
    asset_id = input("Enter Asset ID to return >").strip()
    for item in cameras + laptops:
        if item[0] == asset_id:
            if item[2] == LOANED:
                item[2] = AVAILABLE
                item[3] = ""
                print(f"Returned {item[1]}.")
            else:
                print(f"{item[1]} is already available.")
            return
    print("Item not found.")
def display_counts():
    print_header("AVAILABLE COUNTS")
    cam_count = count_available(cameras)
    lap_count = count_available(laptops)
    print(f"Cameras available: {cam_count}")
    print(f"Laptops available: {lap_count}")
    print(f"Total available: {cam_count + lap_count}")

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
    choice = menu()
    while choice != 0:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        else:
            print("Invalid choice.")
        choice = menu()
    print("Good Bye")

go()
