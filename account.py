"""
Account model for representing bank account data.

This module defines the Account class which holds all account information
including personal details, balance, transaction history, and security credentials.
"""

import util


class Account:
    """
    Represents a bank account with personal information and transaction history.
    
    Attributes:
        name (str): Account holder's full name
        DOB (str): Date of birth in day/month/year format
        email (str): Account holder's email address
        pin (str): SHA256 hashed PIN for security
        balance (float): Current account balance
        created_at (str): Account creation timestamp
        history (list): List of transaction records
    """
    
    def __init__(self, name='John',
                 dob='15/8/1947',
                 email='xyz@gmail.com',
                 pin=12345,
                 balance=0.0,
                 created_at=None,
                 history=None
                 ) -> None:
        """
        Initialize a new Account instance.
        
        Args:
            name (str): Account holder's name. Defaults to 'John'
            dob (str): Date of birth in day/month/year format. Defaults to '15/8/1947'
            email (str): Email address. Defaults to 'xyz@gmail.com'
            pin (int/str): PIN number. Defaults to 12345
            balance (float): Initial balance. Defaults to 0.0
            created_at (str): Creation timestamp. Auto-generated if not provided
            history (list): Transaction history. Auto-initialized as empty list if not provided
        """
        if history is None:
            history = []

        if created_at is None:
            created_at = util.get_time()

        self.name = name
        self.DOB = dob
        self.email = email
        self.pin = pin
        self.balance = balance
        self.created_at = created_at
        self.history = history

    def deposit(self, amount: float) -> None:
        """
        Add funds to the account and record the transaction.
        
        Args:
            amount (float): Amount to deposit (must be positive)
        """
        self.balance += amount
        mes = {
            'type': 'deposit',
            'amount': amount,
            'time': util.get_time(),
            'Current Balance': self.balance
        }
        self.history.append(mes)

    def withdraw(self, amount: float) -> bool:
        """
        Withdraw funds from the account if sufficient balance exists.
        
        Records the transaction in history if successful.
        
        Args:
            amount (float): Amount to withdraw
        
        Returns:
            bool: True if withdrawal successful, False if insufficient funds
        """
        if self.balance >= amount:
            self.balance -= amount
            mes = {
                'type': 'withdraw',
                'amount': amount,
                'time': util.get_time(),
                'Current Balance': self.balance
            }
            self.history.append(mes)
            return True

        return False

    def transferred_money(self, amount: float, name: str) -> bool:
        """
        Transfer funds to another account if sufficient balance exists.
        
        Records the outgoing transfer transaction if successful.
        
        Args:
            amount (float): Amount to transfer
            name (str): Recipient's name
        
        Returns:
            bool: True if transfer successful, False if insufficient funds
        """
        if self.balance >= amount:
            self.balance -= amount
            mes = {
                'type': 'transfer',
                'transferred_to': name,
                'amount': amount,
                'time': util.get_time(),
                'Current Balance': self.balance
            }
            self.history.append(mes)
            return True
        return False

    def got_money(self, amount: float, name: str) -> None:
        """
        Receive funds from another account.
        
        Records the incoming transfer transaction.
        
        Args:
            amount (float): Amount received
            name (str): Sender's name
        """
        self.balance += amount
        mes = {
            'type': 'receive',
            'received_from': name,
            'amount': amount,
            'time': util.get_time(),
            'Current Balance': self.balance
        }
        self.history.append(mes)