# Banking System

A simple command-line banking system application built with Python that allows users to manage their bank accounts with essential operations.

## Overview

This is an intermediate-level Python project that implements a basic banking system with account management, deposits, withdrawals, money transfers, and transaction history tracking. The application uses an in-memory dictionary to store account data.

## Features

- **Create Account**: Create a new bank account with customer name and age
- **Deposit Money**: Add funds to your account
- **Withdraw Money**: Withdraw funds from your account (with balance validation)
- **Check Balance**: View your current account balance
- **Transfer Money**: Transfer funds between two accounts
- **Transaction History**: View all deposits, withdrawals, and transfers for your account

## Requirements

- Python 3.10 or higher (uses `match-case` statement which requires Python 3.10+)

## Installation

1. Clone or download the project files
2. No external dependencies required - uses only Python standard library

## How to Run

```bash
python main.py
```

After running the command, you'll see the main menu:

```
Welcome to Banking System

1: Create Account
2: Deposit
3: Withdraw
4: Balance
5: Transfer
6: Transfer History
7: Exit
```

## Usage Guide

### 1. Create Account
- Select option `1` from the menu
- Enter your name
- Enter your age
- You will receive a unique account ID

### 2. Deposit Money
- Select option `2` from the menu
- Enter your account ID
- Enter the amount to deposit
- Your balance will be updated and transaction recorded

### 3. Withdraw Money
- Select option `3` from the menu
- Enter your account ID
- Enter the amount to withdraw
- The system will verify you have sufficient balance before processing
- Your balance will be updated and transaction recorded

### 4. Check Balance
- Select option `4` from the menu
- Enter your account ID
- Your current balance will be displayed

### 5. Transfer Money
- Select option `5` from the menu
- Enter your account ID (sender)
- Enter the recipient's account ID
- Enter the transfer amount
- The system will verify you have sufficient balance
- Both accounts will be updated with the transaction recorded

### 6. Transaction History
- Select option `6` from the menu
- Enter your account ID
- All transactions (deposits, withdrawals, transfers) will be displayed

### 7. Exit
- Select option `7` to exit the application

## Example Session

```
Welcome to Banking System

1: Create Account
2: Deposit
3: Withdraw
4: Balance
5: Transfer
6: Transfer History
7: Exit

Enter your choice: 1
Enter Name: John Doe
Enter Age: 30

Account Created Successfully
Your id is: 1

Enter your choice: 2
Enter ID: 1
Enter Amount: 1000

Amount Added Successfully
Your balance is: 1000.0

Enter your choice: 4
Enter ID: 1

Current balance is: 1000.0

Enter your choice: 7
```

## Data Structure

The application uses a dictionary to store account information:

```python
bank = {
    account_id: {
        "name": "Customer Name",
        "age": 30,
        "balance": 0.0,
        "history": ["Transaction 1", "Transaction 2", ...]
    }
}
```

## Account Information

Each account contains:
- **name**: Customer's name
- **age**: Customer's age
- **balance**: Current account balance (initially 0.0)
- **history**: List of all transactions performed on the account

## Limitations

- Account IDs are generated sequentially based on the number of existing accounts
- Data is stored in memory only - all account information is lost when the program closes
- No authentication or security features (no passwords)
- No transaction fee implementation
- No overdraft protection or minimum balance requirements

## Future Enhancements

Possible improvements for future versions:
- Persistent data storage using database or file I/O
- User authentication with passwords
- Transaction fees
- Interest calculations
- Overdraft protection
- Admin features for account management
- Detailed date/time tracking for transactions
- Account closing functionality

## Project Structure

```
Banking System/
├── main.py          # Main application file with all functions
└── README.md        # This file
```

## Author

Created as an intermediate Python learning project.

## License

This project is free to use and modify for educational purposes.
