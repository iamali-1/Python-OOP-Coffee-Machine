

class Inventory:

    def __init__(self):
        self.coffee = 100
        self.milk = 1000
        self.water = 1000
        self.sugar = 1000

    def check_ingredients(self, recipe):

        if self.coffee < recipe['coffee']:
            print("Low on Coffee")
            return False
        
        if self.milk < recipe['milk']:
            print("Low on Milk")
            return False
        
        if self.water < recipe['water']:
            print("Low on Water")
            return False
        
        if self.sugar < recipe['sugar']:
            print("Low on Sugar")
            return False
        
        return True
    
    def use_ingredients(self, recipe):

        self.coffee -= recipe['coffee']
        self.milk -= recipe['milk']
        self.water -= recipe['water']
        self.sugar -= recipe['sugar']


class CoffeeTypes:

    espresso = {
        "coffee": 8,
        "milk": 0,
        "water": 50,
        "sugar": 5
    }

    latte = {
        "coffee": 8,
        "milk": 180,
        "water": 30,
        "sugar": 8
    }

    capuccino = {
        "coffee": 8,
        "milk": 120,
        "water": 30,
        "sugar": 8
        }