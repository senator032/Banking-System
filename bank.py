"""
Bank service module that coordinates all banking operations.

This module implements the Bank class which manages user authentication,
account operations, data persistence, and the main event loop for the
banking system application.
"""

from database import DataBase
import util
from account import Account


class Bank:
    """
    Main banking service that coordinates user interactions and operations.
    
    Handles account creation, authentication, transactions, and data persistence.
    Maintains the current logged-in user's account and ID during a session.
    
    Attributes:
        id (int): Currently logged-in account ID (-1 if not logged in)
        account (Account): Currently logged-in account object
        db (DataBase): Database instance for persistence
    """
    
    def __init__(self):
        """Initialize the Bank service with database and default state."""
        self.id = -1
        self.account = Account()
        self.db = DataBase()

    def run(self) -> None:
        """
        Main event loop for the banking system.
        
        Displays the main menu and handles user choices:
        1. Create a new account
        2. Login to existing account
        3. Exit the program
        """
        while True:
            util.print_menu()
            choice = util.get_int('choice')

            match choice:
                case 1:
                    self.create_account()
                case 2:
                    if self.log_in():
                        print("\nLogin Successful")
                        self.run_inner()
                    else:
                        print("\nXX Login Failed XX")
                case 3:
                    break
                case _:
                    print("Invalid choice")

    def run_inner(self) -> None:
        """
        Inner event loop for logged-in users.
        
        Displays account operations menu and handles user choices:
        1. Deposit funds
        2. Withdraw funds
        3. Check account balance
        4. Transfer money to another account
        5. View transaction history
        6. View account details
        7. Delete account
        8. Logout/Exit
        """
        while True:
            util.print_inner_menu()
            choice = util.get_int('choice')
            match choice:
                case 1:
                    self.deposit()
                case 2:
                    self.withdraw()
                case 3:
                    print(f"\nCurrent Balance: {self.account.balance}")
                case 4:
                    self.transfer()
                case 5:
                    self.transaction_history()
                case 6:
                    self.account_details()
                case 7:
                    if self.delete_account():
                        print("\nAccount Deleted Successfully")
                    else:
                        print("\nAccount Deleted Failed")
                    break
                case 8:
                    self.id = -1
                    self.account = None
                    break
                case _:
                    print("Invalid choice")

    def delete_account(self) -> bool:
        """
        Delete the currently logged-in account.
        
        Prompts user to verify their PIN (hashed) with up to 3 attempts
        before deleting the account from the database.
        
        Returns:
            bool: True if deletion successful, False if too many failed attempts
        """
        pin = util.hash_pin(str(util.get_int("PIN")))
        attempts = 0
        while pin != self.account.pin:
            attempts += 1
            if attempts >= 3:
                print("Too many failed attempts")
                return False
            print("Incorrect PIN!\nTry again")
            pin = util.hash_pin(str(util.get_int("PIN")))

        self.db.delete_account(self.id)
        self.id = -1
        self.account = None
        return True

    def account_details(self) -> None:
        """Display the currently logged-in account's details."""
        print("\nAccount Details:")
        data = self.to_dict(self.account)

        print(f"Name: {data['name']}")
        print(f"DOB: {data['DOB']}")
        print(f"Email: {data['email']}")
        print(f"Balance: {data['balance']}")
        print(f"Created At: {data['created_at']}")

    def transaction_history(self) -> None:
        """Display the complete transaction history for the current account."""
        print("\nTransaction History:")
        for transaction in self.account.history:
            for key, val in transaction.items():
                print(f"{key}: {val}")
            print()

    def transfer(self) -> None:
        """
        Transfer funds from current account to another account.
        
        Validates the recipient account ID (must exist and not be same as sender),
        allowing up to 3 attempts. Updates both accounts and persists changes.
        Displays success/failure message and updated balance.
        """
        amount = util.get_float("Amount")
        id2 = util.get_int("ID2")
        attempts = 0

        while (not self.db.account_exists(id2)) or self.id == id2:
            attempts += 1
            if attempts >= 3:
                print("Too many failed attempts")
                return
            print("Incorrect ID!\nTry again")
            id2 = util.get_int("ID2")

        obj = self.db.load_data(id2)
        account2 = self.to_account(obj)
        if self.account.transferred_money(amount, obj['name']):
            account2.got_money(amount, self.account.name)

            self.db.save_data(id2, self.to_dict(account2))
            self.db.save_data(self.id, self.to_dict(self.account))

            print(f"Transfer Successful\nCurrent Balance: {self.account.balance}")
        else:
            print("Insufficient funds")

    def withdraw(self) -> None:
        """
        Withdraw funds from the current account.
        
        Validates sufficient balance before processing. Updates balance
        and transaction history, then persists changes to database.
        """
        amount = util.get_float("Amount")
        if self.account.withdraw(amount):
            self.db.save_data(self.id, self.to_dict(self.account))
            print(f"Withdrawal Successful\nCurrent Balance: {self.account.balance}")
        else:
            print("Insufficient funds")

    def deposit(self) -> None:
        """
        Deposit funds into the current account.
        
        Adds the specified amount to the balance, records the transaction
        in history, and persists changes to the database.
        """
        amount = util.get_float("Amount")
        self.account.deposit(amount)

        self.db.save_data(self.id, self.to_dict(self.account))
        print(f"Deposit Successful\nCurrent Balance: {self.account.balance}")

    def to_account(self, data: dict) -> Account:
        """
        Convert a dictionary to an Account object.
        
        Args:
            data (dict): Account data dictionary (typically loaded from JSON)
        
        Returns:
            Account: Account object with data from the dictionary
        """
        name = data["name"]
        dob = data["DOB"]
        email = data["email"]
        pin = data["pin"]
        balance = data["balance"]
        created_at = data["created_at"]
        history = data["history"]

        return Account(name, dob, email, pin, balance, created_at, history)

    def to_dict(self, account: Account) -> dict:
        """
        Convert an Account object to a dictionary for JSON serialization.
        
        Args:
            account (Account): Account object to convert
        
        Returns:
            dict: Dictionary containing account data ready for persistence
        """
        data = {
            'name': account.name,
            'DOB': account.DOB,
            'email': account.email,
            'pin': account.pin,
            'balance': account.balance,
            'created_at': account.created_at,
            'history': account.history
        }
        return data

    def create_account(self) -> None:
        """
        Create a new bank account with user-provided information.
        
        Collects name, email, DOB, and PIN from user. Hashes the PIN
        using SHA256 before storage. Assigns auto-incremented ID to the
        new account and persists it to the database.
        """
        name = util.get_name()
        email = util.get_email()
        dob = util.get_dob()
        pin = util.hash_pin(str(util.get_int("PIN")))

        new_account = Account(name, dob, email, pin)
        self.db.create_account(self.to_dict(new_account))

        print("Account Created Successfully")

    def log_in(self):
        """
        Authenticate user login with account ID and PIN.
        
        Validates account ID exists (3 attempts allowed), then validates
        PIN matches stored hashed PIN (3 attempts allowed). If both validations
        pass, sets the current account and ID for this session.
        
        Returns:
            bool: True if login successful, False if validation fails
        """
        ID = util.get_int("ID")
        attempts = 0
        while not self.db.account_exists(ID):
            attempts += 1
            if attempts >= 3:
                print("Too many failed attempts")
                return False
            print("Incorrect ID!\nTry again")
            ID = util.get_int("ID")

        obj = self.db.load_data(ID)
        pin = util.hash_pin(str(util.get_int("PIN")))

        attempts = 0
        while pin != obj["pin"]:
            attempts += 1
            if attempts >= 3:
                print("Too many failed attempts")
                return False
            print("Incorrect PIN!\nTry again")
            pin = util.hash_pin(str(util.get_int("PIN")))

        self.id = ID
        self.account = self.to_account(obj)
        return True
