
# =====================================
# INTERACTIVE CALCULATOR & UNIT CONVERTER
# =====================================

# Conversion factors
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to read valid numbers
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b


# Kilometres to Miles
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]


# Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32


# Kilograms to Pounds
def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]


# Display menu
def display_menu():
    print("\n===================================")
    print("     INTERACTIVE CALCULATOR")
    print("===================================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. KM to Miles")
    print("6. Celsius to Fahrenheit")
    print("7. KG to Pounds")
    print("8. Exit")
    print("===================================")


# Main function
def main():

    while True:

        display_menu()

        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":

            print("\n--- ADDITION ---")
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            print("Result:", add(a, b))

        elif choice == "2":

            print("\n--- SUBTRACTION ---")
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            print("Result:", subtract(a, b))

        elif choice == "3":

            print("\n--- MULTIPLICATION ---")
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            print("Result:", multiply(a, b))

        elif choice == "4":

            print("\n--- DIVISION ---")
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            print("Result:", divide(a, b))

        elif choice == "5":

            print("\n--- KM TO MILES ---")
            km = read_number("Enter kilometres: ")

            result = km_to_miles(km)

            print("Converted Miles:", round(result, 4))

        elif choice == "6":

            print("\n--- CELSIUS TO FAHRENHEIT ---")
            c = read_number("Enter Celsius: ")

            result = celsius_to_fahrenheit(c)

            print("Converted Fahrenheit:", round(result, 2), "F")

        elif choice == "7":

            print("\n--- KG TO POUNDS ---")
            kg = read_number("Enter kilograms: ")

            result = kg_to_pounds(kg)

            print("Converted Pounds:", round(result, 4), "lbs")

        elif choice == "8":

            print("\nThank you for using the calculator!")
            print("Goodbye!")
            break

        else:

            print("\nInvalid option!")
            print("Please select a number between 1 and 8.")

        input("\nPress Enter to continue...")


# Program execution
if __name__ == "__main__":
    main()
