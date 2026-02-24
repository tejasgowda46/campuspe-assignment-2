# Program to calculate factorial with step-by-step display

num = int(input("Enter a number: "))

# Handle negative numbers
if num < 0:
    print("Factorial is not defined for negative numbers.")

# Handle 0 separately
elif num == 0:
    print("0! = 1")

else:
    factorial = 1
    steps = ""

    # Calculate factorial using loop
    for i in range(num, 0, -1):
        factorial *= i
        steps += str(i)
        if i != 1:
            steps += " × "

    # Display result with steps
    print(f"{num}! = {steps} = {factorial}")