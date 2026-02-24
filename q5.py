# Restaurant Bill Splitting Program

# Taking inputs
subtotal = float(input("Enter total bill: "))
num_people = int(input("Number of people: "))
tax_percent = float(input("Tax percentage: "))
tip_percent = float(input("Tip percentage: "))

# Calculate tax amount
tax_amount = (tax_percent / 100) * subtotal

# Bill after adding tax
after_tax = subtotal + tax_amount

# Calculate tip on amount after tax
tip_amount = (tip_percent / 100) * after_tax

# Final total bill
total_bill = after_tax + tip_amount

# Amount per person (avoid division by zero)
if num_people > 0:
    per_person = total_bill / num_people
else:
    per_person = 0.0

# Display formatted bill breakdown
print("\n=== BILL BREAKDOWN ===")
print(f"Subtotal:    ₹{subtotal:.2f}")
print(f"Tax ({tax_percent:.0f}%):   ₹{tax_amount:.2f}")
print(f"After tax:   ₹{after_tax:.2f}")
print(f"Tip ({tip_percent:.0f}%):   ₹{tip_amount:.2f}")
print(f"Total:       ₹{total_bill:.2f}")
print(f"Per person:  ₹{per_person:.2f}")