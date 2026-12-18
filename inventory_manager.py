"""Inventory Manager: A command-line inventory tracking application.

Author: Johnny Aggor
Course: CPS 310
Project: Inventory Manager
"""

INVENTORY_FILE = "inventory.txt"


def display_menu():
    """Display the available Inventory Manager menu options."""
    print("\nInventory Manager")
    print("1. View inventory")
    print("2. Add an item")
    print("3. Update an item quantity")
    print("4. Remove an item")
    print("5. Search inventory")
    print("6. View inventory summary")
    print("7. Exit")


def load_inventory(filename):
    """Load inventory items from a text file into a list of dictionaries."""
    inventory = []

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line:
                    name, category, quantity = line.split("|")

                    item = {
                        "name": name,
                        "category": category,
                        "quantity": int(quantity),
                    }

                    inventory.append(item)

    except FileNotFoundError:
        return []

    return inventory


def save_inventory(inventory, filename):
    """Save all inventory items to a text file."""
    with open(filename, "w") as file:
        for item in inventory:
            name = item["name"]
            category = item["category"]
            quantity = item["quantity"]

            file.write(f"{name}|{category}|{quantity}\n")


def view_inventory(inventory):
    """Display all inventory items in a numbered list."""
    if not inventory:
        print("No inventory items found.")
        return

    print("\nInventory:")

    for number, item in enumerate(inventory, start=1):
        print(
            f"{number}. {item['name']} | {item['category']} | Quantity: {item['quantity']}"
        )


def validate_new_item(inventory, name, category, quantity):
    """Validate a new inventory item."""
    if not name.strip() or "|" in name:
        return "Invalid item name."

    for item in inventory:
        if item["name"].lower() == name.lower():
            return "An item with this name already exists."

    if not category.strip() or "|" in category:
        return "Invalid category."

    if not str(quantity).isdecimal():
        return "Quantity must be a nonnegative whole number."

    return None


def add_item(inventory):
    """Add a new inventory item after validating user input."""
    name = input("Enter the item name: ").strip()
    category = input("Enter the category: ").strip()
    quantity_input = input("Enter the quantity: ").strip()

    error = validate_new_item(inventory, name, category, quantity_input)

    if error is not None:
        print(error)
        return

    item = {"name": name, "category": category, "quantity": int(quantity_input)}

    inventory.append(item)
    save_inventory(inventory, INVENTORY_FILE)

    print("Item added successfully.")


def update_item_quantity(inventory, item_number, new_quantity):
    """Update an item's quantity after validation."""
    if item_number < 1 or item_number > len(inventory):
        return False

    if new_quantity < 0:
        return False

    inventory[item_number - 1]["quantity"] = new_quantity
    return True


def update_quantity(inventory):
    """Update the quantity of an existing inventory item."""
    if not inventory:
        print("No inventory items found.")
        return

    view_inventory(inventory)

    item_input = input("Enter the item number to update: ").strip()

    if not item_input.isdecimal():
        print("Invalid item number.")
        return

    item_number = int(item_input)

    if item_number < 1 or item_number > len(inventory):
        print("Item number is out of range.")
        return

    quantity_input = input("Enter the new quantity: ").strip()

    if not quantity_input.isdecimal():
        print("Quantity must be a nonnegative whole number.")
        return

    new_quantity = int(quantity_input)

    update_item_quantity(inventory, item_number, new_quantity)
    item = inventory[item_number - 1]

    save_inventory(inventory, INVENTORY_FILE)

    print(f"{item['name']} quantity updated to {new_quantity}.")


def remove_item_by_number(inventory, item_number):
    """Remove an item using its displayed number."""
    if item_number < 1 or item_number > len(inventory):
        return None

    return inventory.pop(item_number - 1)


def remove_item(inventory):
    """Remove an inventory item using its displayed number."""
    if not inventory:
        print("No inventory items found.")
        return

    view_inventory(inventory)

    item_input = input("Enter the item number to remove: ").strip()

    if not item_input.isdecimal():
        print("Invalid item number.")
        return

    item_number = int(item_input)

    if item_number < 1 or item_number > len(inventory):
        print("Item number is out of range.")
        return

    removed_item = remove_item_by_number(inventory, item_number)

    save_inventory(inventory, INVENTORY_FILE)

    print(f"Item removed: {removed_item['name']}")


def find_matching_items(inventory, search_term):
    """Return matching inventory items regardless of capitalization."""
    search_term = search_term.strip().lower()

    if not search_term:
        return []

    matches = []

    for item in inventory:
        if search_term in item["name"].lower():
            matches.append(item)

    return matches


def search_inventory(inventory):
    """Search inventory items by name, ignoring capitalization."""
    search_term = input("Enter an item name to search: ").strip()

    if not search_term:
        print("Search term cannot be empty.")
        return

    matches = find_matching_items(inventory, search_term)

    if not matches:
        print("No inventory items matched your search.")
        return

    print("\nSearch Results:")

    for number, item in enumerate(matches, start=1):
        print(
            f"{number}. {item['name']} | {item['category']} | Quantity: {item['quantity']}"
        )


def calculate_summary(inventory):
    """Calculate inventory statistics."""
    total_items = len(inventory)
    total_quantity = 0
    low_stock = 0
    category_counts = {}

    for item in inventory:
        total_quantity += item["quantity"]

        if item["quantity"] < 5:
            low_stock += 1

        category = item["category"].lower()
        category_counts[category] = category_counts.get(category, 0) + 1

    return {
        "total_items": total_items,
        "total_quantity": total_quantity,
        "low_stock": low_stock,
        "category_counts": category_counts,
    }


def display_summary(inventory):
    """Display inventory statistics."""
    summary = calculate_summary(inventory)

    print("\nInventory Summary")
    print(f"Unique items: {summary['total_items']}")
    print(f"Total quantity: {summary['total_quantity']}")
    print(f"Low-stock items: {summary['low_stock']}")

    print("\nCategory Counts:")

    for category, count in summary["category_counts"].items():
        print(f"{category.title()}: {count}")


def main():
    """Run the Inventory Manager menu until the user exits."""
    inventory = load_inventory(INVENTORY_FILE)

    while True:
        display_menu()

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            view_inventory(inventory)
        elif choice == "2":
            add_item(inventory)
        elif choice == "3":
            update_quantity(inventory)
        elif choice == "4":
            remove_item(inventory)
        elif choice == "5":
            search_inventory(inventory)
        elif choice == "6":
            display_summary(inventory)
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
