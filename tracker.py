# Expense Tracker - Installment 7: Remembers and Never Crashes
# Author: Angel Mae V. Lorilla
# Shows the landing page, records expenses, lists them,
# and checks if the total is against your budget.

def print_banner():
#print the banner 
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)

def print_menu():
#print the main menu 
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")

def print_footer(name):
#prints the footer
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Angel Mae V. Lorilla  |  Installment 7")
    print("=" * 40)

def ask_number(prompt):
    while True:
        try: 
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")

def load_expenses():
    expenses = []
    try: 
        with open("expenses.csv", "r") as file:
            for line in file:
                item, amount, category = line.strip().split(",")
                expenses.append({"item": item, "amount": float(amount), "category": category})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses

def save_expenses(expenses):
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")

def calculate_tax(subtotal, tax_percent):
#calculates the tax based on the subtotal and tax
    return subtotal * (tax_percent / 100)

def size_message(amount):
#prints a message based on the size of the expense
    if amount > 200:
        return"  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."

def add_expense(expenses):
#adds an expense to the list of expenses
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower().replace(",", "")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))
    save_expenses(expenses)

def show_expenses(expenses):
#prints the list of expenses
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):  ${expense['amount']}")
        number += 1

def show_total(expenses, tax_percent, budget):
#shows the total expenses, tax, and budget status
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    count = len(expenses)
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent}%):\t${tax:.2f}")
    print(f"  Grand Total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${-left:.2f}!")
    elif total >= 0.9 * budget:
        print(f"  Careful:\tonly ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")

def main():
#main function to run the expense tracker
    print_banner()
    expenses = load_expenses()

    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your Budget? ")
    print(f"Welcome, {name}!")

    expenses = load_expenses()

    while True:
        print_menu()
        option = input("Choose 1-4: ").strip()

        if option == "1":
            add_expense(expenses)
        elif option == "2":
            show_expenses(expenses)
        elif option == "3":
            show_total(expenses, tax_percent, budget)
        elif option == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")

# Run the main function
main()