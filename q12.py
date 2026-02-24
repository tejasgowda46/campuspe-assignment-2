# Multiplication Table Program

# Input from user
number = int(input("Enter number: "))
range_end = int(input("Enter range (end): "))

print(f"\nMultiplication Table of {number}")
for i in range(1, range_end + 1):
    print(f"{number} x {i} = {number * i}")

# Bonus: Full multiplication table (1-10 for numbers 1-10)
print("\n=== FULL MULTIPLICATION TABLE (1-10) ===\n")

# Print header row
print("    ", end="")
for i in range(1, 11):
    print(f"{i:4}", end="")
print()

print("    " + "-" * 40)

# Print table grid
for i in range(1, 11):
    print(f"{i:2} |", end="")
    for j in range(1, 11):
        print(f"{i * j:4}", end="")
    print()