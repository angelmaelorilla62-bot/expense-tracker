# Expense Tracker - Installment 6: Every Job a Function
# Author: Angel Mae V. Lorilla
# Shows the landing page, records expenses, lists them,
# and checks the total against your budget.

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
    print("Made by: Angel Mae V. Lorilla | Installment 6")
    print("=" * 40)

def calculate_tax(subtotal, tax_percent):
#calculates the tax based on the subtotal and tax
    return subtotal * (tax_percent / 100)

def size_message(amount):
#prints a message based on the size of the expense
    if amount > 200:
        return" Huge expense - are you sure?"
    elif amount > 100:
        return " Big expense."
    elif amount > 50:
        return " Moderate expense."
    else:
        return " Small expense."

def add_expense(expenses):
#adds an expense to the list of expenses
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))

def show_expenses(expenses):
#prints the list of expenses
    if len(expenses) == 0:
        print("No expenses yet.")
        return

    number = 1
    for expense in expenses:
        print(f" {number}. {expense['item']} ({expense['category']}):  ${expense['amount']}")
        number += 1

def show_total(expenses, tax_percent, budget):
#shows the total expenses, tax, and budget status
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f" Expenses:\t\t{len(expenses)}")
    print(f" Subtotal:\t\t${subtotal}")
    print(f" Tax ({tax_percent}%):\t\t${tax}")
    print(f" Grand Total:\t\t${total}")

    if total > budget:
        print(f" Over budget by ${-left}!")
    elif total >= 0.9 * budget:
        print(f" Close: only ${left} left.")
    else:
        print(f" Within budget. ${left} left.")

def main():
#main function to run the expense tracker
    print_banner()
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your Budget? "))
    print(f"Welcome, {name}!")

    expenses = []

    while True:
        print_menu()
        option = input("Choose 1-4: ")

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
            print(" Please choose an option from 1 to 4.")

# Run the main function
main()