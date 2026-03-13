# Function to remove odd numbers
def remove_odd(numbers):
    even_numbers = []

    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)

    return even_numbers

# Main program
numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = remove_odd(numbers)

print("Original list:", numbers)
print("Even numbers only:", result)