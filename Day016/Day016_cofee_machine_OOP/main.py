from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
cofee_maker = CoffeeMaker()
money_machine = MoneyMachine()


is_on = True

while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ")
    if choice == "off":
        is_on = False
    elif choice == "report":
        print(f"Water: {cofee_maker.resources['water']}ml")
        print(f"Milk: {cofee_maker.resources['milk']}ml")
        print(f"Coffee: {cofee_maker.resources['coffee']}g")
        print(f"Money: ${money_machine.profit}")
    else:
        drink = menu.find_drink(choice)
        if cofee_maker.is_resource_sufficient(drink):
            if money_machine.make_payment(drink.cost):
                cofee_maker.make_coffee(drink)
