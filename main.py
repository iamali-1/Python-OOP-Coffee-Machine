from inventory import Inventory, CoffeeTypes

inventory = Inventory()

while True:
    customer_choice = input("What would you like? (Espresso/Latte/Capuccino): \n").lower()

    if customer_choice == "espresso":
        recipe = CoffeeTypes.espresso

    elif customer_choice == 'latte':
        recipe = CoffeeTypes.latte

    elif customer_choice == "capuccino":
        recipe = CoffeeTypes.capuccino

    elif customer_choice == "off":

        print("Coffee Machine is undergoing maintenance. Please come back later.")
        quit()
    else:

        print("Please Enter a Valid Option.")

    if inventory.check_ingredients(recipe):
        inventory.use_ingredients(recipe)
        print(f"Here is your {customer_choice} Coffee ☕. Enjoy!")
    else:
        print("Can not make Coffee. Please choose a different type or wait to refill.")