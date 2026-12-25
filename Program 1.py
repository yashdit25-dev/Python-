# Step 1: Take two numbers as input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Step 2: Perform arithmetic operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Step 3: Print the results
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)

# Guard against division/modulus by zero
if num2 != 0:
    division = num1 / num2
    modulus = num1 % num2
    print("Division:", division)
    print("Modulus:", modulus)
else:
    print("Division: Cannot divide by zero")
    print("Modulus: Cannot calculate modulus with zero")