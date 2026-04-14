import json
import os
from datetime import datetime
from typing import Dict, List


EXPENSES_FILE = "expenses.json"
DATE_FORMAT = "%Y-%m-%d"


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def load_expenses() -> List[Dict]:
    if not os.path.exists(EXPENSES_FILE):
        return []

    try:
        with open(EXPENSES_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
    except (json.JSONDecodeError, OSError):
        pass
    return []


def save_expenses(expenses: List[Dict]) -> None:
    with open(EXPENSES_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=2)


def format_currency(amount: float) -> str:
    return f"${amount:,.2f}"


def parse_amount(raw_value: str) -> float:
    amount = float(raw_value)
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return amount


def parse_date(raw_date: str) -> str:
    raw_date = raw_date.strip()
    if not raw_date:
        return datetime.now().strftime(DATE_FORMAT)

    datetime.strptime(raw_date, DATE_FORMAT)
    return raw_date


def prompt_enter_to_continue() -> None:
    input("\nPress Enter to continue...")


def print_header(title: str) -> None:
    print("=" * 60)
    print(f"{title:^60}")
    print("=" * 60)


def print_table(expenses: List[Dict]) -> None:
    if not expenses:
        print("No expenses found.")
        return

    header = f"{'ID':<4} {'Date':<12} {'Category':<15} {'Amount':>12}  Description"
    print(header)
    print("-" * 60)

    for index, expense in enumerate(expenses, start=1):
        date = expense.get("date", "")
        category = expense.get("category", "")
        amount = format_currency(float(expense.get("amount", 0)))
        description = expense.get("description", "")
        print(f"{index:<4} {date:<12} {category:<15} {amount:>12}  {description}")

    print("-" * 60)
    total = sum(float(item.get("amount", 0)) for item in expenses)
    print(f"{'':<33} {'Total:':<8} {format_currency(total):>12}")


def add_expense(expenses: List[Dict]) -> None:
    clear_screen()
    print_header("Add Expense")

    while True:
        try:
            amount = parse_amount(input("Amount: ").strip())
            break
        except ValueError as exc:
            print(f"Invalid amount: {exc}")

    category = input("Category: ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    description = input("Description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Description: ").strip()

    while True:
        raw_date = input("Date (YYYY-MM-DD, leave empty for today): ")
        try:
            date = parse_date(raw_date)
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date,
    }
    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added successfully.")
    prompt_enter_to_continue()


def view_all_expenses(expenses: List[Dict]) -> None:
    clear_screen()
    print_header("All Expenses")
    print_table(expenses)
    prompt_enter_to_continue()


def filter_by_category(expenses: List[Dict]) -> None:
    clear_screen()
    print_header("Filter By Category")
    category = input("Enter category: ").strip()
    filtered = [
        item
        for item in expenses
        if item.get("category", "").lower() == category.lower()
    ]

    print()
    print_table(filtered)
    prompt_enter_to_continue()


def show_total_spent(expenses: List[Dict]) -> None:
    clear_screen()
    print_header("Total Spent")
    total = sum(float(item.get("amount", 0)) for item in expenses)
    print(f"Total spent across all expenses: {format_currency(total)}")
    prompt_enter_to_continue()


def main() -> None:
    expenses = load_expenses()

    while True:
        clear_screen()
        print_header("Expense Tracker")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Filter by category")
        print("4. Show total spent")
        print("5. Exit")
        print("-" * 60)

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all_expenses(expenses)
        elif choice == "3":
            filter_by_category(expenses)
        elif choice == "4":
            show_total_spent(expenses)
        elif choice == "5":
            clear_screen()
            print("Goodbye!")
            break
        else:
            print("\nInvalid choice. Please select a number between 1 and 5.")
            prompt_enter_to_continue()


if __name__ == "__main__":
    main()
