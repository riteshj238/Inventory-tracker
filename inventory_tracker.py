inventory = {}


def add_product():
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))

    if name in inventory:
        inventory[name] += quantity
    else:
        inventory[name] = quantity

    print(f"{name} added successfully!")



def view_inventory():
    print("\nCurrent Inventory:")

    if not inventory:
        print("Inventory is empty")
    else:
        for product, qty in inventory.items():
            print(f"{product} : {qty}")



def place_order():
    product = input("Enter product name: ")

    if product not in inventory:
        print("Product not found")
        return

    quantity = int(input("Enter order quantity: "))

    if inventory[product] >= quantity:
        inventory[product] -= quantity
        print("Order placed successfully")
    else:
        print("Not enough stock")


while True:
    print("\n===== INVENTORY MENU =====")
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Place Order")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_inventory()

    elif choice == "3":
        place_order()

    elif choice == "4":
        print("Program Closed")
        break

    else:
        print("Invalid Choice")
