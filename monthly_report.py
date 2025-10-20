# Commit 4: Added code review comments

# REVIEW: Consider storing reports in a file for future reference
# REVIEW: UI could be improved using a GUI framework like Tkinter
# REVIEW: Add functionality to handle multiple months

def calculate_report(income, expenses):
    if any(i < 0 for i in income) or any(e < 0 for e in expenses):
        print("Error: Income or expenses cannot be negative.")
        return

    total_income = sum(income)
    total_expenses = sum(expenses)
    savings = total_income - total_expenses

    print("\n===== Monthly Financial Report =====")
    print(f"Total Income   : ₹{total_income}")
    print(f"Total Expenses : ₹{total_expenses}")
    print(f"Savings        : ₹{savings}")

def get_user_input():
    try:
        income = list(map(int, input("Enter income values (comma-separated): ").split(',')))
        expenses = list(map(int, input("Enter expense values (comma-separated): ").split(',')))
        return income, expenses
    except ValueError:
        print("Error: Please enter only numbers.")
        return [], []

def display_ui():
    print("===== Monthly Report Generator =====")

if __name__ == "__main__":
    display_ui()
    income, expenses = get_user_input()
    if income and expenses:
        calculate_report(income, expenses)
