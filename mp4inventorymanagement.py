# Inventory Management System using Tuples

# Inventory Tuple (Item Name, Price)
inventory = (
    ("Laptop", 70000),
    ("Mouse", 1500),
    ("Keyboard", 2500),
    ("Monitor", 12000)
)

# Function to display all inventory items
def display_inventory():
    print("\n📦 Inventory Items:")
    for item in inventory:
        print(f"{item[0]} - Rs.{item[1]}")

# Function to search for an item
def search_item(name):
    found = next((item for item in inventory if item[0].lower() == name.lower()), None)
    if found:
        print(f"\n{name} is available at Rs.{found[1]}")
    else:
        print(f"\n{name} is not available in the inventory.")

# Function to remove an item (reassign new tuple)
def remove_item(name):
    global inventory
    inventory = tuple(item for item in inventory if item[0].lower() != name.lower())
    print(f"\n{name} has been removed from inventory.")

# ---------------- Example Usage ----------------
display_inventory()
search_item("Mouse")
remove_item("Keyboard")
display_inventory()
