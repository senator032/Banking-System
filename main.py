"""
Banking System - Entry Point

This is the main entry point for the banking system application.
It initializes the Bank service and starts the interactive event loop.
"""

from bank import Bank

if __name__ == "__main__":
    bank = Bank()
    bank.run()