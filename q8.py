# Program to check whether a year is a leap year

# Input year from user
year = int(input("Enter a year: "))

# Check leap year conditions
if year % 4 == 0:
    if year % 100 != 0:
        is_leap = True
        reason = "Divisible by 4 and not divisible by 100."
    else:
        if year % 400 == 0:
            is_leap = True
            reason = "Divisible by 4, divisible by 100, and divisible by 400."
        else:
            is_leap = False
            reason = "Divisible by 4 and 100 but not divisible by 400."
else:
    is_leap = False
    reason = "Not divisible by 4."

# Display result
print("\n=== LEAP YEAR CHECK ===")
if is_leap:
    print(f"{year}: Leap year")
else:
    print(f"{year}: NOT leap year")

print("Reason:", reason)