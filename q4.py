from datetime import datetime, date

# Ask user for birth year
birth_year = int(input("Enter your birth year (YYYY): "))

# Get current date
today = datetime.now()
current_year = today.year

# Basic age calculation
current_age = current_year - birth_year

# Age calculations (approximate)
age_months = current_age * 12
age_days = current_age * 365  # Approximate (not accounting for leap years)
age_hours = age_days * 24
age_minutes = age_hours * 60
years_to_100 = 100 - current_age

# Display approximate results
print("\n--- Approximate Age Details ---")
print("Current Age:", current_age)
print("Age in months:", age_months)
print("Age in days (approx):", age_days)
print("Age in hours:", age_hours)
print("Age in minutes:", age_minutes)
print("Years until age 100:", years_to_100)

# Bonus: Exact birth date calculation
print("\n--- Bonus: Exact Age Calculation ---")
day = int(input("Enter birth day (DD): "))
month = int(input("Enter birth month (MM): "))
year = int(input("Enter birth year (YYYY): "))

# Create birth date object
birth_date = date(year, month, day)

# Calculate exact age in days
exact_days = (date.today() - birth_date).days

# More precise calculations
exact_years = exact_days // 365
exact_months = exact_days // 30  # Approximate month length
exact_hours = exact_days * 24
exact_minutes = exact_hours * 60

# Display precise results
print("\n--- Exact Age Details ---")
print("Exact age in years:", exact_years)
print("Exact age in months (approx):", exact_months)
print("Exact age in days:", exact_days)
print("Exact age in hours:", exact_hours)
print("Exact age in minutes:", exact_minutes)