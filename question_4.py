# Function to calculate sum
def sum_list(numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total

# Main program
numbers = [4, 7, 2, 9, 5]

result = sum_list(numbers)

print("List:", numbers)
print("Sum:", result)