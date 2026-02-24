# Movie Ticket Pricing System

# Inputs
age = int(input("Enter age: "))
day = input("Enter day of week: ").strip().lower()
tickets = int(input("Enter number of tickets: "))

# Determine base price based on age
if age < 3:
    base_price = 0
    category = "Free"
elif 3 <= age <= 12:
    base_price = 150
    category = "Child"
elif 13 <= age <= 59:
    base_price = 300
    category = "Adult"
else:
    base_price = 200
    category = "Senior"

# Calculate subtotal before discount
subtotal = base_price * tickets

# Determine discount (20% for Friday-Sunday)
if day in ["friday", "saturday", "sunday"]:
    discount_rate = 0.20
else:
    discount_rate = 0.0

discount_amount = subtotal * discount_rate
final_amount = subtotal - discount_amount

# Display results
print("\n=== MOVIE TICKET BILL ===")
print(f"Category: {category}")
print(f"Base price per ticket: ₹{base_price:.2f}")
print(f"Number of tickets: {tickets}")
print(f"Subtotal: ₹{subtotal:.2f}")

if discount_rate > 0:
    print(f"Discount (20%): -₹{discount_amount:.2f}")
else:
    print("Discount: ₹0.00")

print(f"Total amount: ₹{final_amount:.2f}")