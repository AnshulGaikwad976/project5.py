# Armstrong Number Checker

# Get user input
num = int(input("Enter a number: "))

# Save the original number
original_num = num

# Find the number of digits
n = len(str(num))

# Initialize sum
sum_of_powers = 0

# Calculate sum of digits raised to the power n
while num > 0:
    digit = num % 10
    sum_of_powers += digit ** n
    num //= 10

# Check if Armstrong
if original_num == sum_of_powers:
    print(f"{original_num} is an Armstrong number.")
else:
    print(f"{original_num} is not an Armstrong number.")