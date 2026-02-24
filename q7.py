# Temperature Converter with Menu-Based System

while True:
    print("\n=== TEMPERATURE CONVERTER ===")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    print("5. Fahrenheit to Kelvin")
    print("6. Kelvin to Fahrenheit")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "7":
        print("Exiting program. Goodbye!")
        break

    if choice in ["1", "2", "3", "4", "5", "6"]:
        temp = float(input("Enter temperature value: "))

        # Perform conversion based on user choice
        if choice == "1":
            result = (temp * 9/5) + 32
            print(f"{temp:.2f}°C = {result:.2f}°F")

        elif choice == "2":
            result = (temp - 32) * 5/9
            print(f"{temp:.2f}°F = {result:.2f}°C")

        elif choice == "3":
            result = temp + 273.15
            print(f"{temp:.2f}°C = {result:.2f}K")

        elif choice == "4":
            result = temp - 273.15
            print(f"{temp:.2f}K = {result:.2f}°C")

        elif choice == "5":
            result = (temp - 32) * 5/9 + 273.15
            print(f"{temp:.2f}°F = {result:.2f}K")

        elif choice == "6":
            result = (temp - 273.15) * 9/5 + 32
            print(f"{temp:.2f}K = {result:.2f}°F")

    else:
        print("Invalid choice! Please select a valid option (1-7).")