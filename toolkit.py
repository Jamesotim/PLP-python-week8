# Personal Mini-Toolkit - PLP Week 8

# This list stores items added by the user.
my_items = []


# Tool 1: Even/Odd Checker
def even_odd_checker():
    try:
        number = int(input("Enter a whole number: "))

        if number % 2 == 0:
            print(f"{number} is even.")
        else:
            print(f"{number} is odd.")

    except ValueError:
        print("Please enter a valid whole number.")


# Tool 2: Simple Calculator
def simple_calculator():
    try:
        first = float(input("Enter the first number: "))
        second = float(input("Enter the second number: "))

        print("Choose: +, -, *, /")
        operation = input("Enter operation: ")

        if operation == "+":
            result = first + second
        elif operation == "-":
            result = first - second
        elif operation == "*":
            result = first * second
        elif operation == "/":
            if second == 0:
                print("You cannot divide by zero.")
                return
            result = first / second
        else:
            print("Invalid operation.")
            return

        print(f"Result: {result}")

    except ValueError:
        print("Please enter valid numbers.")


# Tool 3: Personal List Manager
def personal_list_manager():
    while True:
        print("\n--- Personal List Manager ---")
        print("1. Add item")
        print("2. View items")
        print("3. Remove item")
        print("4. Return to main menu")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            item = input("Enter item to add: ").strip()

            if item:
                my_items.append(item)
                print(f"{item} was added.")
            else:
                print("Item cannot be empty.")

        elif choice == "2":
            if my_items:
                print("\nYour items:")
                for index, item in enumerate(my_items, start=1):
                    print(f"{index}. {item}")
            else:
                print("Your list is empty.")

        elif choice == "3":
            if my_items:
                for index, item in enumerate(my_items, start=1):
                    print(f"{index}. {item}")

                try:
                    number = int(input("Enter item number to remove: "))

                    if 1 <= number <= len(my_items):
                        removed = my_items.pop(number - 1)
                        print(f"{removed} was removed.")
                    else:
                        print("Invalid item number.")

                except ValueError:
                    print("Please enter a valid number.")
            else:
                print("Your list is empty.")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please choose 1-4.")


# Main program
def main():
    print("Welcome to my Personal Mini-Toolkit!")

    while True:
        print("\n===== WELCOME TO MY PERSONAL MINI-TOOLKIT =====")
        print("1. Even/Odd Checker")
        print("2. Simple Calculator")
        print("3. Personal List Manager")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            even_odd_checker()
        elif choice == "2":
            simple_calculator()
        elif choice == "3":
            personal_list_manager()
        elif choice == "4":
            print("Thank you for using my toolkit. Goodbye!")
            break
        else:
            print(f"'{choice}' is not valid. Please choose 1-4.")


if __name__ == "__main__":
    main()