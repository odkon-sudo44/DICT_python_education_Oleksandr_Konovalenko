# 6-th stage
# 1 cup of coffee (200 ml of water and 50 ml of milk and also 15 g of coffee beans)

class CoffeeMachine:

    recipes = {
        "1": {"name": "espresso", "water": 250, "milk": 0, "beans": 16, "price": 52},
        "2": {"name": "latte", "water": 350, "milk": 75, "beans": 20, "price": 131},
        "3": {"name": "cappuccino", "water": 200, "milk": 100, "beans": 12, "price": 68}
    }

    def __init__(self):
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550


    def print_state(self):
        print(f"\nThe coffee machine has:")
        print(f"{self.water} ml of water")
        print(f"{self.milk} ml of milk")
        print(f"{self.beans} g of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} \u20B4 of money\n")


    def process_menu(self, action):
        if action == "main":
            return
        elif action == "buy":
            user_choice = input("\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:")
            if user_choice.isdigit() or user_choice.strip().lower() == "back":
                self.process_buy_menu(user_choice)
            else:
                print("Choose a valid value")
        elif action == "fill":
            self.process_fill_menu()
        elif action == "remaining":
            self.print_state()
        elif action == "take":
            print(f"I gave you {self.money} \u20B4")
            self.money = 0
        else:
            print("Enter a valid option")

    def process_buy_menu(self, choice):
        if choice == "back":
            return

        recipe = self.recipes.get(choice)

        if not recipe:
            print("Unknown coffee type")
            return

        if self.cups < 1:
            print("I do not have enough cups")
        elif self.water < recipe["water"]:
            print("I do not have enough water")
        elif self.milk < recipe["milk"]:
            print("I do not have enough milk")
        elif self.beans < recipe["beans"]:
            print("I do not have enough beans")
        else:
            print(f"I have enough resources, making you a {recipe['name']}!")
            self.cups -= 1
            self.water -= recipe["water"]
            self.milk -= recipe["milk"]
            self.beans -= recipe["beans"]
            self.money += recipe["price"]



    def process_fill_menu(self):
        amount_of_water = input("Write how many ml of water you want to add:")
        amount_of_milk = input("Write how many ml of milk you want to add:")
        amount_of_beans = input("Write how many grams of coffee beans you want to add:")
        amount_of_cups = input("Write how many disposable coffee cups you want to add:")

        if amount_of_water.isdigit() or amount_of_milk.isdigit() or amount_of_beans.isdigit() or amount_of_cups.isdigit():
            amount_of_water = int(amount_of_water)
            amount_of_milk = int(amount_of_milk)
            amount_of_beans = int(amount_of_beans)
            amount_of_cups = int(amount_of_cups)

            self.water += amount_of_water
            self.milk += amount_of_milk
            self.beans += amount_of_beans
            self.cups += amount_of_cups
        else:
            print("Please enter a valid amount of resources")


coffee_machine = CoffeeMachine()
while True:
    entry = input("Write action (buy, fill, take, remaining, exit): ")
    if entry == "exit":
        break
    coffee_machine.process_menu(entry)
