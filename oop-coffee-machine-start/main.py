from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
gameState=True
money_machine=MoneyMachine()
coffee_maker=CoffeeMaker()
menu=Menu()

while gameState==True:
    choice=input(f'What do you wish to have{Menu.get_items()}')
    if choice=='report':
        coffee_maker.report()
        money_machine.report()
    elif choice=='off':
        gameState=False
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink):
            coffee_maker.make_coffee(drink)
        else:
            print('Payment unsuccessful, payment refunded!')





