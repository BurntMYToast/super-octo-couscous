import sys
import re

def read_int(prompt, allow_zero=False):
    while True:
        val = input(prompt).strip()
        if val == "":
            print("Please enter a value.")
            continue
        try:
            n = int(val)
            if n < 0 or (not allow_zero and n == 0):
                print("Enter a positive integer.")
                continue
            return n
        except ValueError:
            print("That is not a valid integer. Try again.")

def read_optional(prompt):
    s = input(prompt).strip()
    return s if s != "" else None

def validate_dob(dob):
    if dob is None:
        return None
    # Simple YYYY-MM-DD check
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", dob):
        return dob
    print("DOB not in YYYY-MM-DD format — saved as None.")
    return None

def initial_phonebook():
    print("=== Create initial phonebook ===")
    rows = read_int("Please enter initial number of contacts: ")
    phone_book = []

    for i in range(rows):
        print(f"\nEnter contact {i + 1} details (press Enter to leave optional fields blank):")
        # Name (mandatory)
        while True:
            name = input("Enter name*: ").strip()
            if name == "":
                print("Name is mandatory. Please enter a name.")
            else:
                break

        # Number (mandatory but allow numeric string like leading zeros)
        while True:
            number_str = input("Enter number* (digits only): ").strip()
            if number_str == "":
                print("Number is mandatory. Please enter a number.")
                continue
            if not number_str.isdigit():
                print("Number must contain digits only. Try again.")
                continue
            number = int(number_str)
            break

        # Email (optional)
        email = read_optional("Enter email: ")

        # DOB (optional, simple format validation)
        dob = validate_dob(read_optional("Enter date of birth (YYYY-MM-DD): "))

        # Category (optional)
        category = read_optional("Enter category (Family/Friends/Work/Others): ")

        phone_book.append([name, number, email, dob, category])

    print("\nInitial phonebook created successfully!\n")
    for idx, contact in enumerate(phone_book, start=1):
        print(f"{idx}. {contact}")
    return phone_book

def menu():
    print("*********************************************************")
    print("1. Display all contacts")
    print("2. Add new contact")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")
    print("*********************************************************")

if __name__ == "__main__":
    try:
        pb = initial_phonebook()
        menu()
    except KeyboardInterrupt:
        print("\nProcess interrupted by user. Exiting.")
        sys.exit(0)
