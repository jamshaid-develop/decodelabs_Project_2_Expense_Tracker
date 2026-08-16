# Project 2 — Expense Tracker

**DecodeLabs | Python Programming | Batch 2026**

## Project Goal
Create a script where users enter expense amounts and the program adds them together and displays the total spent.

## Features
- Enter expense amounts
- Accumulate expenses using `total = total + new_expense`
- View total spent at any time
- Validate numeric input
- Handle `ValueError`
- Continue running until the user chooses Exit

## Core Concepts
- Variables
- Integer conversion
- Arithmetic addition
- Accumulator pattern
- `while` loop
- `if/elif/else`
- `try/except`
- Input validation

## How to Run
```bash
python expense_tracker.py
```

## Example
```text
========== EXPENSE TRACKER ==========
1. Enter the amount spent
2. Exit
3. View total amount spent
Enter your choice (1/2/3): 1
Enter the amount spent: 100
Added: 100

Enter your choice (1/2/3): 1
Enter the amount spent: 50
Added: 50

Enter your choice (1/2/3): 3
Total amount spent: 150
```

## Testing
- Enter several positive integers.
- View the total.
- Enter letters such as `abc`.
- Enter zero.
- Enter an invalid menu choice.
- Exit using option 2.

## Screenshot
Add the final console-output screenshot to `screenshots/`.
