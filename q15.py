# Prime Number Program

# ---------- Part 1: Check if a single number is prime ----------

num = int(input("Enter a number: "))

if num < 2:
    print(f"{num} is NOT a PRIME number")
elif num == 2:
    print("2 is a PRIME number")
else:
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(f"{num} is a PRIME number")
    else:
        print(f"{num} is NOT a PRIME number")

# ---------- Part 2: Find all prime numbers in a given range ----------

start = int(input("Enter start range: "))
end = int(input("Enter end range: "))

primes = []

for n in range(start, end + 1):
    if n >= 2:
        is_prime = True
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(n)

# Display prime numbers in range
print("Prime numbers:", ", ".join(str(p) for p in primes))