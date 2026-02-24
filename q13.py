# Program to calculate Sum, Average, Maximum, and Minimum

count = int(input("How many numbers? "))

numbers = []

# Take inputs using a loop
for i in range(1, count + 1):
    num = float(input(f"Enter number {i}: "))
    numbers.append(num)

if count > 0:
    total_sum = sum(numbers)
    average = total_sum / count
    maximum = max(numbers)
    minimum = min(numbers)

    # Display results
    print("\nResults:")
    print(f"Sum: {total_sum}")
    print(f"Average: {average}")
    print(f"Maximum: {maximum}")
    print(f"Minimum: {minimum}")
else:
    print("No numbers entered!")