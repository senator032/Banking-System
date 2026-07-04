"""
Database management module for persistent account storage.

This module handles all file-based operations for storing and retrieving
account data in JSON format. Each account is stored as a separate JSON file
with a numeric ID as the filename.
"""

import os
import json


class DataBase:
    """
    File-based database for managing bank accounts.
    
    Stores account data as JSON files in a 'data' directory. Account IDs
    are auto-incremented and map directly to filenames (e.g., ID 1 -> 1.json).
    """
    
    def __init__(self) -> None:
        """Initialize database by ensuring the data directory exists."""
        if not os.path.exists('data'):
            os.mkdir('data')

    def create_account(self, data: dict) -> None:
        """
        Create a new account with auto-incremented ID.
        
        Generates the next sequential ID based on existing files
        and saves the account data to a JSON file.
        
        Args:
            data (dict): Account data dictionary containing name, DOB, email,
                        pin (hashed), balance, created_at, and history
        """
        ids = [int(file[:-5]) for file in os.listdir("data")]
        ID = max(ids, default=0) + 1

        self.save_data(ID, data)

    def delete_account(self, ID: int) -> None:
        """
        Delete an account file from the database.
        
        Args:
            ID (int): Account ID to delete
        """
        path = os.path.join('data', f'{ID}.json')
        os.remove(path)

    def load_data(self, ID: int) -> dict:
        """
        Load account data from a JSON file.
        
        Args:
            ID (int): Account ID to load
        
        Returns:
            dict: Account data dictionary, or empty dict if file not found
        """
        path = os.path.join('data', f'{ID}.json')

        if os.path.exists(path):
            with open(f'data/{ID}.json', 'r') as f:
                return json.load(f)
        return {}

    def save_data(self, ID: int, data: dict) -> None:
        """
        Save or update account data to a JSON file.
        
        Args:
            ID (int): Account ID (used as filename)
            data (dict): Account data dictionary to persist
        """
        with open(f'data/{ID}.json', 'w') as f:
            json.dump(data, f, indent=4)

    def account_exists(self, ID: int) -> bool:
        """
        Check if an account exists in the database.
        
        Args:
            ID (int): Account ID to check
        
        Returns:
            bool: True if account exists, False otherwise
        """
        path = os.path.join('data', f'{ID}.json')
        return os.path.exists(path)