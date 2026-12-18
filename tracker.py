# Project: Expense Tracker
# Installment 6: Every Job a Function
# Author: Jeus Leroy L. Armentano
# Description: Same tracker as Installment 5, but every job lives in its own
#              function and each expense is stored as a record in a list.
programmerName = "Jeus Leroy L. Armentano"


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print(" " * 12 + "EXPENSE TRACKER")
    print(" " * 8 + "Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print(" " * 2 + "[1] Add an expense")
    print(" " * 2 + "[2] View all expenses")
    print(" " * 2 + "[3] Show total spent")
    print(" " * 2 + "[4] Exit")


def print_footer(name):
    """Print the footer with the programmer's name."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return the size message for an amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense and append it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expense = {"item": item, "amount": amount, "category": category}
    expenses.append(expense)
    print("  " + size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        number = 1
        for expense in expenses:
            print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
            number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total
    print("-" * 40)
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")
    if total > budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")
    print("-" * 40)


def main():
    """Run the whole tracker."""
    expenses = []
    print_banner()
    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate? "))
    budget = float(input("Budget? "))
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
        else:
            print("  Please choose 1, 2, 3 or 4.")

    print_footer(programmerName)


main()