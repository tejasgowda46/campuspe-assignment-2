# Variables for student information
name = "John Doe"
age = 20
course = "Python Programming"
college = "ABC University"
email = "john@example.com"

# Card width
width = 40

# Function to print a formatted line inside the box
def print_line(label="", value=""):
    if label and value:
        content = f"{label:<8}: {value}"
    else:
        content = ""
    print(f"║ {content:<{width-4}} ║")

# Top border
print("╔" + "═" * (width - 2) + "╗")

# Title
title = "STUDENT BIO CARD"
print(f"║ {title:^{width-4}} ║")

# Middle separator
print("╠" + "═" * (width - 2) + "╣")

# Empty line
print_line()

# Information lines
print_line("Name", name)
print_line("Age", f"{age} years")

# Empty line
print_line()

print_line("Course", course)
print_line("College", college)

# Empty line
print_line()

print_line("Email", email)

# Empty line
print_line()

# Bottom border
print("╚" + "═" * (width - 2) + "╝")