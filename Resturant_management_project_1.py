#Define the Menu of Resturant

menu = {
    'Pizza': 1500,
    'Pasta': 700,
    'Burger': 500,
    'Sandwich': 300,
    'ColdDrink': 100,
    'IceCream': 200,
    'Salad': 250,
    'Soup': 350,
    'FrenchFries': 400,
    'Noodles': 600,
    'SpringRolls': 450,
    'ChickenWings': 800,
    'LoadedFries': 900,
    'IcecreamScope': 120,
    'ChocolateShake': 250,
}

#Greeting the customer
print("Welcome to the Mini Restaurant Management System!")
print('Pizza: Rs1500\nPasta: Rs700\nBurger: Rs500\nSandwich: Rs300\nColdDrink: Rs100\nIceCream: Rs200\nSalad: Rs250\nSoup: Rs350\nFrenchFries: Rs400\nNoodles: Rs600\nSpringRolls: Rs450\nChickenWings: Rs800\nLoadedFries: Rs900\nIcecreamScope: Rs120\nChocolateShake: Rs250')
#Taking order from customer
order_total = 0

item_1 = input('Enter the first item you want to order: ')
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your Item {item_1} has been added to your order")
else:
    print(f"Sorry, {item_1} is not available in our menu.")

another_item = input('Do you want to order another item? (yes/no): ')
if another_item == 'yes':
    item_2 = input('Enter the second item you want to order: ')
    if item_2 in menu:
        order_total += menu[item_2]
        print(f'Item {item_2} has been added to your order.')
    else:
        print(f'Sorry, {item_2} is not available in our menu.')

print(f'Your total amount is Rs{order_total}.')