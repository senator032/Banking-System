# Banking System

A simple command-line banking system written in Python. Each account is persisted as a JSON file in the data/ directory (data/<id>.json).

## Overview

This intermediate-level project implements a basic banking system with account creation, deposits, withdrawals, transfers and per-account transaction history. The program stores accounts on disk (one JSON file per account) and includes simple password protection.

## Features

- Create Account (name, age, password)
- Deposit Money
- Withdraw Money (balance validation)
- Check Balance
- Transfer Money between accounts
- View Transaction History

## Requirements

- Python 3.10 or higher (uses the match-case statement)

## Installation

1. Clone or download the project
2. No external dependencies required (standard library only)

## How to run

```bash
python main.py
```

## Menus

Main menu (shown at startup):

1: Create Account
2: Already have an account
3: Exit

After logging in with an existing account (ID + password), the account menu is shown:

1: Deposit
2: Withdraw
3: Balance
4: Transfer
5: Transfer History
6: Exit

## Data storage

Each account is stored as a JSON file at data/<id>.json with the following fields:

- name: string
- age: integer
- password: string (stored in plain text)
- balance: float
- history: list of transaction strings
- created_at: timestamp string

## Important notes & limitations

- Account IDs are assigned sequentially (1, 2, 3, ...) based on files in the data/ directory.
- Data persistence uses plain JSON files in data/ (not a database).
- Passwords are stored in plain text in the JSON files — do not use this for sensitive data.
- No concurrent access handling or input sanitization; suitable for learning and small demos only.

## Example session

1. Run `python main.py`
2. Choose `1` to create an account and note your ID
3. Choose `2` -> enter ID and password to log in
4. Use the account menu to deposit, withdraw, transfer, or view history

## Project structure

```
Banking System/
├── main.py
└── README.md
```

## License

Educational / example code. Use and modify freely for learning purposes.