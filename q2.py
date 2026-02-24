# Ask user for two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Handle division and modulus safely (avoid division by zero)
if num2 != 0:
    division = num1 / num2
    modulus = num1 % num2
else:
    division = "Undefined (division by zero)"
    modulus = "Undefined (modulus by zero)"

exponentiation = num1 ** num2

# Display results
print("\nResults:")
print(f"{num1:g} + {num2:g} = {addition:g}")
print(f"{num1:g} - {num2:g} = {subtraction:g}")
print(f"{num1:g} * {num2:g} = {multiplication:g}")

# Format division to 2 decimal places if valid
if isinstance(division, float):
    print(f"{num1:g} / {num2:g} = {division:.2f}")
else:
    print(f"{num1:g} / {num2:g} = {division}")

if isinstance(modulus, float):
    print(f"{num1:g} % {num2:g} = {modulus:g}")
else:
    print(f"{num1:g} % {num2:g} = {modulus}")

print(f"{num1:g} ^ {num2:g} = {exponentiation:g}")