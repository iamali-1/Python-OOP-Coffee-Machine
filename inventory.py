class Inventory:
    def __init__(self):
        self.coffee = 100
        self.milk = 1000
        self.water = 1000
        self.sugar = 1000

    def check_ingredients(self, recipe):

        if self.coffee < recipe["coffee"]:
            print("Low on Coffee")
            return False

        if self.milk < recipe["milk"]:
            print("Low on Milk")
            return False

        if self.water < recipe["water"]:
            print("Low on Water")
            return False

        if self.sugar < recipe["sugar"]:
            print("Low on Sugar")
            return False

        return True

    def use_ingredients(self, recipe):

        self.coffee -= recipe["coffee"]
        self.milk -= recipe["milk"]
        self.water -= recipe["water"]
        self.sugar -= recipe["sugar"]


class CoffeeTypes:
    espresso = {"coffee": 8, "milk": 0, "water": 50, "sugar": 5}

    latte = {"coffee": 8, "milk": 180, "water": 30, "sugar": 8}

    cappuccino = {"coffee": 8, "milk": 120, "water": 30, "sugar": 8}


class CustomCoffee:
    def __init__(self):
        while True:
            self.coffee = int(input("How many grams of Coffee? "))
            self.milk = int(input("How many ml Milk? "))
            self.water = int(input("How many ml Water? "))
            self.sugar = int(input("How many grams of Sugar? "))

            self.recipe = {
                "coffee": self.coffee,
                "milk": self.milk,
                "water": self.water,
                "sugar": self.sugar,
            }
            if self.check_serving_size():
                break
            else:
                print("Please enter values again for a valid serving")

    def check_serving_size(self):
        self.valid = True

        if self.coffee > 20:
            print("Too much Coffee for one serving. Choose a lesser value")
            self.valid = False

        if self.milk > 300:
            print("Too much milk for one serving. Choose a lesser value")
            self.valid = False

        if self.water > 300:
            print("Too much water for one serving. Choose a lesser value")
            self.valid = False

        if self.sugar > 30:
            print("Too much sugar for one serving. Choose a lesser value")
            self.valid = False

        return self.valid
