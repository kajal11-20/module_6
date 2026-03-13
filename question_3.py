# Function to convert gallons to liters
def gallon_to_liter(gallons):
    return gallons * 3.785

# Main program
while True:
    gallons = float(input("Enter gasoline in gallons (negative to stop): "))

    if gallons < 0:
        break

    liters = gallon_to_liter(gallons)
    print("Liters:", liters)