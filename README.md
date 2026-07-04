# Banking System 🏦

A comprehensive terminal-based banking application built in Python that simulates a complete bank account workflow with secure PIN authentication, file-based persistence, financial operations, and complete transaction history tracking.

## 📋 Table of Contents

- [Features](#-features)
- [System Architecture](#-system-architecture)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Usage](#-usage)
- [Data Security](#-data-security)
- [Module Documentation](#-module-documentation)

---

## ✨ Features

### Core Banking Operations
- ✅ **Create Account** - Register new accounts with personal details and secure PIN
- ✅ **Secure Login** - Authenticate with Account ID and SHA256-hashed PIN
- ✅ **Deposit Funds** - Add money to accounts with transaction recording
- ✅ **Withdraw Funds** - Remove funds with balance validation
- ✅ **Transfer Money** - Send funds between accounts with verification
- ✅ **Check Balance** - View current account balance instantly
- ✅ **Transaction History** - Complete audit trail of all account activities
- ✅ **Account Details** - View personal account information
- ✅ **Delete Account** - Remove account with PIN confirmation

### Security Features
- 🔒 **SHA256 PIN Hashing** - PINs encrypted using industry-standard SHA256 algorithm
- 🔐 **Failed Attempt Limiting** - Maximum 3 failed attempts for ID and PIN verification
- ✔️ **Comprehensive Input Validation** - All user inputs thoroughly validated
- 🛡️ **No Plaintext Passwords** - All PINs hashed before storage
- 📋 **Complete Audit Trail** - All transactions timestamped and recorded

### What This Project Does

This project lets users:
1. Create secure bank accounts with validated personal information
2. Authenticate securely using ID and hashed PIN
3. Perform financial operations (deposit, withdraw, transfer)
4. Monitor account balance and transaction history
5. Manage account settings and deletion

All account data is stored locally as JSON files in the `data/` folder with no external database or third-party dependencies.

## 📚 Project Goal

This is a comprehensive learning project demonstrating:
- Object-oriented programming (OOP) in Python
- Secure authentication mechanisms (PIN hashing with SHA256)
- Command-line interface (CLI) design patterns
- Input validation and error handling
- File-based data persistence (JSON storage)
- Modular architecture and separation of concerns
- Transaction history and audit logging
- Best practices for sensitive data handling

---

## 🏗️ System Architecture

The banking system follows a modular, layered architecture:

```
┌─────────────────────────────────────────────┐
│           main.py (Entry Point)             │
└──────────────────┬──────────────────────────┘
                   │
┌──────────────────▼──────────────────────────┐
│     bank.py (Service Layer)                 │
│  - Event loops (main & inner)               │
│  - Business logic & coordination            │
│  - Account operations                       │
└──────────┬──────────────────────┬───────────┘
           │                      │
    ┌──────▼────────┐    ┌────────▼──────────┐
    │ account.py    │    │ database.py       │
    │ (Data Model)  │    │ (Persistence)     │
    │ - Account     │    │ - DataBase class  │
    │ - Transactions│    │ - JSON storage    │
    └───────────────┘    └────────┬──────────┘
                                  │
                         ┌────────▼──────────┐
                         │   data/ (JSON)    │
                         │ 1.json, 2.json... │
                         └───────────────────┘
           │
           └─────────────────────────────────┐
                                             │
                                    ┌────────▼──────────┐
                                    │ util.py           │
                                    │ (Utilities)       │
                                    │ - Input validation│
                                    │ - PIN hashing     │
                                    │ - Menu display    │
                                    └───────────────────┘
```

### Layer Responsibilities

1. **Presentation Layer** (`util.py`, `main.py`)
   - User input collection and validation
   - Menu display and user interaction
   - PIN hashing utility

2. **Service Layer** (`bank.py`)
   - Orchestrates business operations
   - Manages authentication workflows
   - Coordinates data persistence

3. **Data Layer** (`account.py`, `database.py`)
   - `Account`: In-memory account representation
   - `DataBase`: File-based persistence (JSON)
   - Transaction history management

## 📁 Project Structure

```
Banking System/
├── main.py              # Program entry point
├── bank.py              # Banking service (main business logic)
├── account.py           # Account model and transaction methods
├── database.py          # File-based database (JSON persistence)
├── util.py              # Utility functions (input validation, hashing)
├── README.md            # Comprehensive documentation
├── data/                # Account data directory (auto-created)
│   ├── 1.json          # Account ID 1 (auto-generated on account creation)
│   ├── 2.json          # Account ID 2
│   └── ...
└── __pycache__/         # Python cache (auto-generated)
```

### File Descriptions

| File | Purpose | Key Responsibilities |
|------|---------|----------------------|
| `main.py` | Entry Point | Initializes Bank and starts the event loop |
| `bank.py` | Core Service | Handles all banking operations and user workflows |
| `account.py` | Data Model | Defines account structure and transaction methods |
| `database.py` | Persistence Layer | Manages JSON file operations for data storage |
| `util.py` | Utilities | Input validation, PIN hashing, menu display |
| `data/` | Storage | Auto-created directory storing account JSON files |

## 📋 Requirements

- **Python**: 3.10 or newer (required for `match` statement syntax)
- **Dependencies**: None - uses only Python standard library modules

### Standard Library Modules Used
- `hashlib` - SHA256 cryptographic hashing for PIN security
- `datetime` - Timestamp generation for transactions
- `json` - Data serialization and file storage
- `os` - File and directory operations

## 🚀 Installation & Setup

### Step 1: Prerequisites Check
```bash
python --version  # Verify Python 3.10+
```

### Step 2: Clone/Download Project
```bash
git clone <repository-url>
cd Banking-System
```

### Step 3: No Additional Installation Needed
All dependencies are from Python's standard library. No `pip install` required!

### Step 4: Run the Application
```bash
python main.py
```

The program displays an interactive menu in the terminal.

---

## 📖 Usage Guide

### Getting Started

#### Running the Application
```bash
python main.py
```

**Output:**
```
1. Create Account
2. Login Account
3. Exit

Enter choice:
```

### Main Menu Options

#### Option 1: Create Account

**What It Does:** Register a new bank account with personal details

**Information Required:**
- **Name**: Alphabetic characters and spaces only
- **Email**: Must contain '@' symbol (e.g., user@example.com)
- **DOB**: Date of birth in `day/month/year` format (e.g., 25/12/1990)
- **PIN**: Numeric PIN (e.g., 1234) - will be SHA256 hashed for security

**Step-by-Step:**
```
Enter name: Jane Smith
Enter email: jane@example.com
Enter your DOB(format: day/month/year)
25/12/1990
Enter PIN: 1234
Account Created Successfully
```

**Result:** Account created with auto-incremented ID (note this ID for login)

**Security Note:** PIN is immediately hashed with SHA256 before storage. Raw PIN never stored.

#### Option 2: Login Account

**What It Does:** Authenticate and access your account

**Authentication Steps:**
1. Enter Account ID (from account creation)
2. Enter PIN
3. Maximum 3 failed attempts for each field

**Step-by-Step:**
```
Enter ID: 1
Enter PIN: 1234
Login Successful

1. Deposit
2. Withdraw
3. Check Balance
...
```

**Security Features:**
- Failed attempts tracked separately for ID and PIN
- After 3 failures on ID: returned to main menu
- After 3 failures on PIN: returned to main menu
- PIN compared using SHA256 hash verification

#### Option 3: Exit

Cleanly exits the application.

---

### Account Operations Menu

Once logged in, access these operations:

```
1. Deposit
2. Withdraw
3. Check Balance
4. Transfer Money
5. Transaction History
6. Get Account Details
7. Delete Account
8. Exit (Logout)
```

#### 1. Deposit

**What It Does:** Add funds to your account

**Input:** Positive amount (e.g., 5000)

**Example:**
```
Enter Amount: 5000
Deposit Successful
Current Balance: 5000
```

**What Happens Behind the Scenes:**
- Amount added to balance
- Transaction recorded with timestamp
- History updated
- Changes immediately saved to JSON file

#### 2. Withdraw

**What It Does:** Remove funds from your account

**Input:** Positive amount ≤ current balance

**Example - Success:**
```
Enter Amount: 2000
Withdrawal Successful
Current Balance: 3000
```

**Example - Insufficient Balance:**
```
Enter Amount: 10000
Insufficient funds
```

**Protection:** Overdrafts prevented - cannot withdraw more than available

#### 3. Check Balance

**What It Does:** Display current account balance

**No Input Required** - instant display

**Example:**
```
Current Balance: 3000
```

#### 4. Transfer Money

**What It Does:** Send funds to another account

**Inputs:**
1. Amount (positive, ≤ balance)
2. Recipient Account ID

**Validations:**
- Recipient account must exist
- Cannot transfer to yourself
- Sufficient balance required
- Maximum 3 attempts for invalid ID

**Example - Success:**
```
Enter Amount: 1000
Enter ID2: 2
Transfer Successful
Current Balance: 2000
```

**Example - Insufficient Balance:**
```
Enter Amount: 5000
Enter ID2: 2
Insufficient funds
```

**Example - Invalid Recipient:**
```
Enter Amount: 1000
Enter ID2: 999
Incorrect ID!
Try again
(max 3 attempts)
```

**What Happens:**
- Amount deducted from sender's account
- Amount added to recipient's account
- Transaction recorded for BOTH accounts
- Both accounts saved to disk automatically

#### 5. Transaction History

**What It Does:** Display complete audit trail of all transactions

**Information Shown:**
- Transaction type (deposit/withdraw/transfer/receive)
- Amount involved
- Timestamp of transaction
- Current balance after transaction
- Transfer source/destination name

**Example Output:**
```
Transaction History:

type: deposit
amount: 5000.0
time: Sunday, 05 July 2026, 12:30 PM
Current Balance: 5000.0

type: withdraw
amount: 2000.0
time: Sunday, 05 July 2026, 12:35 PM
Current Balance: 3000.0

type: transfer
transferred_to: John Doe
amount: 1000.0
time: Sunday, 05 July 2026, 12:40 PM
Current Balance: 2000.0

type: receive
received_from: Alice Brown
amount: 500.0
time: Sunday, 05 July 2026, 01:00 PM
Current Balance: 2500.0
```

#### 6. Get Account Details

**What It Does:** Display account profile information

**Information Shown:**
- Full name
- Date of birth
- Email address
- Current balance
- Account creation date and time

**Example:**
```
Account Details:
Name: Jane Smith
DOB: 25/12/1990
Email: jane@example.com
Balance: 2500.0
Created At: Sunday, 05 July 2026, 12:25 PM
```

#### 7. Delete Account

**What It Does:** Permanently remove account from database

**Security:** Requires PIN verification (max 3 attempts)

**Example - Success:**
```
Enter PIN: 1234
Account Deleted Successfully
```

**Example - Wrong PIN:**
```
Enter PIN: 9999
Incorrect PIN!
Try again
(after 3 failures: "Too many failed attempts")
```

**What Happens:**
- Account JSON file deleted from `data/` directory
- Session ends
- Returned to main menu
- **Permanent deletion** - data cannot be recovered

#### 8. Exit (Logout)

**What It Does:** Safely logout from current account

**Result:**
- Session cleared
- Returned to main menu
- Can login as different user or exit application

---

## 🔒 Data Security

### PIN Hashing with SHA256

#### Why This Matters
PINs are sensitive authentication credentials. They must never be stored in plaintext.

#### How It Works

**1. Account Creation (PIN Storage)**
```
User enters PIN: 1234
        ↓
System applies SHA256 hash
        ↓
SHA256("1234") = a665a45920422f9d417e4867efdc4fb8a04a1f3fff1a6be01d31e7a2d40d7cc
        ↓
Only the hash is stored in database
Plaintext PIN is discarded
```

**2. Login Authentication (PIN Verification)**
```
User enters PIN: 1234
        ↓
System applies SHA256 hash to entered PIN
        ↓
SHA256("1234") = a665a45920422f9d417e4867efdc4fb8a04a1f3fff1a6be01d31e7a2d40d7cc
        ↓
Compare hash with stored hash
        ↓
If hashes match → LOGIN SUCCESS
If hashes differ → LOGIN FAILED
```

#### Properties of SHA256
- ✅ **Deterministic**: Same input always produces same output
- ✅ **Fast**: Suitable for repeated verification
- ✅ **One-way**: Impossible to reverse hash back to PIN
- ✅ **Collision-resistant**: Extremely unlikely two different inputs produce same hash
- ✅ **Industry standard**: Widely used for security-critical applications

#### Security Features

**1. Failed Attempt Limiting**
- **ID Verification**: Maximum 3 failed attempts
- **PIN Verification**: Maximum 3 failed attempts (after ID succeeds)
- **Account Deletion**: Maximum 3 failed PIN attempts
- **Effect**: Prevents brute-force attacks

**2. Input Validation**
- **Names**: Letters and spaces only (no special characters)
- **Emails**: Must contain '@' symbol
- **DOB**: Must be valid calendar date
- **Amounts**: Must be positive numbers
- **PIN**: Must be numeric, converted to string before hashing

**3. No Plaintext Storage**
- PIN: Stored as 64-character SHA256 hash
- All sensitive operations use hashed comparison

---

## 💾 Data Storage Format

### Database Structure

Accounts stored in `data/` directory as JSON files.

**File Naming Convention:** `<AccountID>.json`
- Example: `1.json`, `2.json`, `3.json`, etc.

### Account Data Schema

```json
{
    "name": "Jane Smith",
    "DOB": "25/12/1990",
    "email": "jane@example.com",
    "pin": "a665a45920422f9d417e4867efdc4fb8a04a1f3fff1a6be01d31e7a2d40d7cc",
    "balance": 2500.50,
    "created_at": "Sunday, 05 July 2026, 12:25 PM",
    "history": [
        {
            "type": "deposit",
            "amount": 5000,
            "time": "Sunday, 05 July 2026, 12:30 PM",
            "Current Balance": 5000
        },
        {
            "type": "withdraw",
            "amount": 2500.50,
            "time": "Sunday, 05 July 2026, 12:45 PM",
            "Current Balance": 2499.50
        }
    ]
}
```

### Field Descriptions

| Field | Type | Example | Description |
|-------|------|---------|-------------|
| `name` | String | "Jane Smith" | Account holder's full name |
| `DOB` | String | "25/12/1990" | Date of birth in day/month/year format |
| `email` | String | "jane@example.com" | Email address |
| `pin` | String | "a665a45920..." | SHA256 hashed PIN (64 hex chars) |
| `balance` | Float | 2500.50 | Current account balance |
| `created_at` | String | "Sunday, 05 July 2026..." | Account creation timestamp |
| `history` | Array | [...] | List of transaction records |

### Transaction Record Format

```json
{
    "type": "deposit|withdraw|transfer|receive",
    "amount": 1000.0,
    "time": "Sunday, 05 July 2026, 12:30 PM",
    "Current Balance": 5000.0,
    "transferred_to": "Optional - recipient name for transfers",
    "received_from": "Optional - sender name for receives"
}
```

### Data Persistence Behavior

- Changes saved **immediately** after each operation
- No buffering - all data current on disk
- Automatic recovery from failures (data intact on restart)
- Each account isolated in separate file (no single point of failure)

---

## 📚 Module Documentation

### `main.py` - Entry Point

**Purpose:** Program entry point that initializes and starts the banking system

```python
from bank import Bank

if __name__ == "__main__":
    bank = Bank()
    bank.run()
```

**Responsibilities:**
- Import Bank service
- Create Bank instance
- Start main event loop

---

### `bank.py` - Banking Service Core

**Purpose:** Main service layer that coordinates all banking operations

#### Class: `Bank`

**Attributes:**
```python
self.id          # Currently logged-in Account ID (int, -1 if not logged in)
self.account     # Currently logged-in Account object (Account, None if not logged in)
self.db          # Database instance for persistence (DataBase)
```

**Methods:**

| Method | Purpose |
|--------|---------|
| `__init__()` | Initialize bank with database |
| `run()` | Main event loop handling primary menu |
| `run_inner()` | Inner loop for logged-in user operations |
| `create_account()` | Register new account |
| `log_in()` | Authenticate user |
| `deposit()` | Process deposit transaction |
| `withdraw()` | Process withdrawal transaction |
| `transfer()` | Process money transfer |
| `delete_account()` | Delete account with PIN verification |
| `account_details()` | Display account info |
| `transaction_history()` | Display transaction history |
| `to_dict()` | Convert Account to JSON-serializable dict |
| `to_account()` | Convert dict to Account object |

---

### `account.py` - Account Data Model

**Purpose:** Defines Account structure and business logic for transactions

#### Class: `Account`

**Attributes:**

| Attribute | Type | Default | Description |
|-----------|------|---------|-------------|
| `name` | str | 'John' | Account holder's name |
| `DOB` | str | '15/8/1947' | Date of birth (day/month/year) |
| `email` | str | 'xyz@gmail.com' | Email address |
| `pin` | str | 12345 | SHA256 hashed PIN |
| `balance` | float | 0.0 | Current balance |
| `created_at` | str | Auto-generated | Creation timestamp |
| `history` | list | [] | Transaction records |

**Methods:**

| Method | Parameters | Returns | Purpose |
|--------|------------|---------|---------|
| `__init__()` | name, dob, email, pin, balance, created_at, history | None | Initialize account |
| `deposit()` | amount: float | None | Add funds and record transaction |
| `withdraw()` | amount: float | bool | Remove funds if balance sufficient |
| `transferred_money()` | amount: float, name: str | bool | Send funds with record |
| `got_money()` | amount: float, name: str | None | Receive funds with record |

---

### `database.py` - Persistence Layer

**Purpose:** Manages file-based account storage using JSON

#### Class: `DataBase`

**Directory Structure:**
```
data/
├── 1.json    (Account ID 1)
├── 2.json    (Account ID 2)
└── ...
```

**Methods:**

| Method | Parameters | Returns | Purpose |
|--------|------------|---------|---------|
| `__init__()` | None | None | Create data directory if missing |
| `create_account()` | data: dict | None | Create new account with auto-incremented ID |
| `load_data()` | ID: int | dict | Load account data from JSON file |
| `save_data()` | ID: int, data: dict | None | Save account data to JSON file |
| `delete_account()` | ID: int | None | Delete account file |
| `account_exists()` | ID: int | bool | Check if account file exists |

---

### `util.py` - Utilities & Input Validation

**Purpose:** Input validation, PIN hashing, and menu display

#### PIN Hashing

```python
def hash_pin(pin: str) -> str:
    """Hash PIN using SHA256 (64-character hex string)"""
    return hashlib.sha256(pin.encode()).hexdigest()
```

#### Input Validation Functions

- `get_int(word)` - Prompt until valid integer
- `get_float(word)` - Prompt until positive float
- `get_name()` - Validate alphabetic characters + spaces
- `get_dob()` - Validate day/month/year calendar date
- `get_email()` - Validate email with '@' symbol

#### Menu Display Functions

- `print_menu()` - Display main menu
- `print_inner_menu()` - Display account operations menu

---

## 🧪 Testing Guide

### Quick Test Scenario

1. **Create two accounts** with different credentials
2. **Login and test deposit/withdraw** on Account 1
3. **Transfer funds** from Account 1 to Account 2
4. **Verify** both accounts received/sent correctly
5. **Check transaction history** for both accounts
6. **View account details** to confirm all info
7. **Delete an account** to test removal

---

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| "data" directory not found | Automatically created on first run |
| Account ID not found | Verify correct ID; IDs auto-increment from 1 |
| PIN not working | Ensure correct PIN; hashing is deterministic |
| Python version error | Upgrade to Python 3.10+ |
| Can't deposit negative amounts | System rejects non-positive amounts |

---

## ⚙️ Configuration & Customization

### Changing Attempt Limit

Edit `bank.py` - Change `if attempts >= 3:` to any number:
```python
if attempts >= 3:  # Change 3 to your preferred limit
    print("Too many failed attempts")
```

### Changing Timestamp Format

Edit `util.py` - Modify `get_time()` strftime:
```python
# Current: '%A, %d %B %Y, %I:%M %p'
# Alternative: '%Y-%m-%d %H:%M:%S' → 2026-07-05 12:30:45
```

---

## 📊 System Limitations

- ⚠️ Single-user (one user per instance)
- ⚠️ Console-based (no GUI)
- ⚠️ No network/remote access
- ⚠️ JSON-only (no database server)
- ⚠️ No concurrent access
- ⚠️ Data not encrypted (hashing only)

These are intentional for a learning project.

---

## 🎓 Learning Outcomes

This project teaches:
- ✅ Object-oriented programming
- ✅ Cryptographic hashing (SHA256)
- ✅ File I/O and JSON
- ✅ CLI application design
- ✅ Input validation and error handling
- ✅ Modular architecture
- ✅ Security best practices
- ✅ State management
- ✅ Data persistence

---

## 📄 License & Credits

This project is provided for educational purposes.

**Technologies:** Python 3.10+, Standard Library  
**Concepts:** OOP, Cryptography, File I/O, CLI Design

---

## 🤝 Future Enhancement Ideas

1. Add SQLite database backend
2. Implement GUI with tkinter
3. Add user roles (admin, customer)
4. Multi-user concurrent access
5. Data encryption (beyond hashing)
6. Interest calculation
7. Loan/credit features
8. Email notifications
9. Audit logging
10. Backup/recovery system

---

**Project Version:** 1.0  
**Last Updated:** July 5, 2026  
**Status:** ✅ Complete with Full Documentation