# Shopping Cart
# For creativity, display the total number of items in cart. 
# Also, saved removed items and prices to respective lists and added menu option to add those things back to cart.


menu = ["add new item", "shopping cart", "remove an item", "total price", "removed regret", "quit"]
cart = []
prices = []
removed_items = [] # for final project creativity
removed_prices = [] # for final project creativity

more_correct_options = True
more_actions = True
more_removing = True
more_restoring = True

action = ""
new_item = ""
new_price = 1.11
total_price = 0

def menu_options():
    # prompt user for input of action of menu.
    global more_correct_options
    global action
    global menu
    print("\nPlease select one of the following:")
    for i in range(0, len(menu)):
        print(f"{i + 1}. {menu[i]}")
    #print(menu)
    number = int(input("Please type the number for an action: "))
    
    # make sure choose an option number in menu.
    while more_correct_options:
        if number >= len(menu) + 1 or number <= 0:
                print("That is not a valid action number.")
                number = int(input("Please type the number for an action: "))
        else:
            more_correct_options = False

    more_correct_options = True
    action = menu[number - 1]


print("Welcome to the Shopping Cart Program!")

menu_options()

while more_actions:
    if action.lower() == "quit":
        more_actions = False
    elif action.lower() == "add new item":
        new_item = input("\nWhat item do you want to add? ")
        cart.append(new_item.lower())
        new_price = float(input(f"What is the price of '{new_item}'? "))
        prices.append(new_price)
        print(f"'{new_item}' has been added to the cart.")
        menu_options()
    elif action.lower() == "shopping cart":
        print(f"\nThe contents of the shopping cart are (total items = {len(cart)}):")
        for ind in range(0, len(cart)):
            print(f"{ind + 1}. {cart[ind]} - ${prices[ind]:.2f}")
        menu_options()
    elif action.lower() == "remove an item":
        # pop() an item to a variable then append to removed_items list
        print(f"\nThe contents of the shopping cart are (total items = {len(cart)}):")
        for i in range(0, len(cart)):
            print(f"{i + 1}. {cart[i]}")
        item_to_remove = int(input("\nWhich item do you want to remove? Please type the number: "))

        while more_removing:
            if item_to_remove >= len(cart) + 1 or item_to_remove <= 0:
                print("That is not a valid item number.")
                item_to_remove = int(input("Please type the number of the item to remove: "))
            else:
                more_removing = False

        more_removing = True # to reset more_removing for when remove an item menu option is chosen again, so loop will start again.

        popped_item = cart.pop(item_to_remove - 1)
        removed_items.append(popped_item)
        popped_price = prices.pop(item_to_remove - 1)
        removed_prices.append(popped_price)
        print(f"'{popped_item}' removed.")
        menu_options()

    elif action.lower() == "total price":
        for price in prices:
            total_price += price
        print(f"\nThe total price of the items in the shopping cart is ${total_price:.2f}")
        total_price = 0  # to reset running total if item added to or removed from cart.
        menu_options()

    elif action.lower() == "removed regret":
        print(f"\nThe removed items are (total items = {len(removed_items)}):")
        for ind2 in range(0, len(removed_items)):
            print(f"{ind2 + 1}. {removed_items[ind2]} - ${removed_prices[ind2]:.2f}")
        item_to_restore = int(input("\nWhich item do you want to add back to cart? Please type the number: "))

        while more_restoring:
            if item_to_restore >= len(cart) + 1 or item_to_remove <= 0:
                print("That is not a valid item number.")
                item_to_restore = int(input("Please type the number of the item to add back to cart: "))
            else:
                more_restoring = False

        more_restoring = True # to reset more_restoring for when "removed regret" menu option is chosen again, so loop will start again.

        restored_item = removed_items.pop(item_to_restore - 1)
        cart.append(restored_item)
        restored_price = removed_prices.pop(item_to_restore - 1)
        prices.append(restored_price)
        print(f"'{restored_item}' added back to cart.")
        menu_options()


print("\nThank you. Good bye.")