# Expense Tracker CLI

A simple command-line expense tracker built with standard Python libraries only.

## Features

- Add expense with:
  - Amount
  - Category
  - Description
  - Date (`YYYY-MM-DD`, defaults to today's date if left blank)
- View all expenses in a formatted table
- Filter expenses by category
- Show total spent across all expenses
- Persist data to `expenses.json`
- Clear and clean terminal output with menu formatting

## Requirements

- Python 3.8+
- No external packages required

## Files

- `main.py` - application entry point and CLI logic
- `expenses.json` - stored expense data
- `README.md` - project documentation

## Run

```bash
python main.py
```

## Usage

1. Start the app.
2. Choose an option from the menu:
   - `1` Add expense
   - `2` View all expenses
   - `3` Filter by category
   - `4` Show total spent
   - `5` Exit
3. Data is automatically saved after adding expenses.

## Expense Format in JSON

Each expense is stored as an object:

```json
{
  "amount": 12.5,
  "category": "Food",
  "description": "Lunch",
  "date": "2026-04-14"
}
```
