import math

# Function to calculate pizza unit price
def pizza_unit_price(diameter, price):

    radius = diameter / 2

    # area in square meters
    area = math.pi * (radius / 100) ** 2

    unit_price = price / area

    return unit_price


# Main program
diameter1 = float(input("Enter diameter of first pizza (cm): "))
price1 = float(input("Enter price of first pizza (€): "))

diameter2 = float(input("Enter diameter of second pizza (cm): "))
price2 = float(input("Enter price of second pizza (€): "))

value1 = pizza_unit_price(diameter1, price1)
value2 = pizza_unit_price(diameter2, price2)

if value1 < value2:
    print("First pizza gives better value for money.")
else:
    print("Second pizza gives better value for money.")