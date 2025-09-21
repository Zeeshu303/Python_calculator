#Enter Input
# Total rent
# Total food cost
# Electricity cost
# Unit per charge
# Person living in house

# Output 
#Total amount to be paid:

rent = int(input("Enter the total rent of the house: "))
food_cost = int(input("Enter the total food cost: "))
electricity_cost = int(input("Enter the electricity cost: "))
unit_charge = int(input("Enter the unit charge: "))
persons = int(input("Enter the number of persons living in the house: "))

# Calculation 
total_bill = electricity_cost * unit_charge

total_amount = (rent + food_cost + total_bill) // persons

print(f"The total amount to be paid by each person is: Rs{total_amount}")
