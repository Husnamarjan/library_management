# Monthly Report Module - Commit 2: Calculation Logic

def calculate_report(income, expenses):
    total_income = sum(income)
    total_expenses = sum(expenses)
    savings = total_income - total_expenses

    print("\n===== Monthly Financial Report =====")
    print(f"Total Income   : ₹{total_income}")
    print(f"Total Expenses : ₹{total_expenses}")
    print(f"Savings        : ₹{savings}")

def display_ui():
    print("===== Monthly Report Generator =====")
    print("Sample report with predefined values...")

if __name__ == "__main__":
    display_ui()
    # Sample data
    calculate_report([5000, 7000, 6000], [2000, 1500, 1200])
