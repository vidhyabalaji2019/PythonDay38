# Shopping Cart System using Tuples

# Initial shopping cart with some products
cart = ("apple", "banana", "milk", "bread", "egg", "milk")

while True:
    print("\n==== Shopping Cart Menu ====")
    print("1. View all products")
    print("2. Add a product")
    print("3. Remove a product")
    print("4. Count a specific product")
    print("5. Display first three items")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        print("\n🛒 Products in your cart:")
        for item in cart:
            print("-", item)

    elif choice == "2":
        new_item = input("Enter the product to add: ").lower()
        cart_list = list(cart)
        cart_list.append(new_item)
        cart = tuple(cart_list)
        print(f"{new_item} has been added to your cart.")

    elif choice == "3":
        remove_item = input("Enter the product to remove: ").lower()
        cart_list = list(cart)
        if remove_item in cart_list:
            cart_list.remove(remove_item)
            cart = tuple(cart_list)
            print(f"{remove_item} has been removed from your cart.")
        else:
            print(f"{remove_item} not found in the cart.")

    elif choice == "4":
        search_item = input("Enter the product to count: ").lower()
        count = cart.count(search_item)
        print(f"{search_item} appears {count} time(s) in your cart.")

    elif choice == "5":
        print("\n🧺 First three items in your cart:")
        print(cart[:3])

    elif choice == "6":
        print("Thank you for using the Shopping Cart System! 🛍️")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 6.")
