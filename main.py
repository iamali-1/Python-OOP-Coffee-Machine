from inventory import Inventory, CoffeeTypes, CustomCoffee

inventory = Inventory()


while True:
    customer_choice = input(
        "What would you like? (Espresso/Latte/Cappuccino/Custom): \n"
    ).lower()

    if customer_choice == "espresso":
        recipe = CoffeeTypes.espresso

    elif customer_choice == "latte":
        recipe = CoffeeTypes.latte

    elif customer_choice == "cappuccino":
        recipe = CoffeeTypes.cappuccino

    elif customer_choice == "custom":
        custom = CustomCoffee()
        if custom.check_serving_size():
            recipe = custom.recipe
        else:
            continue

    elif customer_choice == "off":
        print("Coffee Machine is undergoing maintenance. Please come back later.")
        quit()

    else:
        print("Please Enter a Valid Option.")
        continue

    if inventory.check_ingredients(recipe):
        inventory.use_ingredients(recipe)
        print(f"Here is your {customer_choice} Coffee ☕. Enjoy!")

    else:
        print("Can not make Coffee. Please choose a different type or wait to refill.")
