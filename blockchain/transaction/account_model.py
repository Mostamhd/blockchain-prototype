
from typing import Dict, List


class AccountModel:
    """Manages account balances in the blockchain."""

    def __init__(self) -> None:
        """Initialize the account model."""
        self.accounts: List[str] = []
        self.balances: Dict[str, float] = {}

    def add_account(self, public_key_string: str) -> None:
        """
        Add an account to the model.
        
        """
        if not isinstance(public_key_string, str):
            raise TypeError("Public key must be a string")
            
        if not public_key_string:
            raise ValueError("Public key cannot be empty")
            
        if public_key_string not in self.accounts:
            self.accounts.append(public_key_string)
            self.balances[public_key_string] = 0.0

    def get_balance(self, public_key_string: str) -> float:
        """
        Get the balance of an account.
                
        """
        if not isinstance(public_key_string, str):
            raise TypeError("Public key must be a string")
            
        if not public_key_string:
            raise ValueError("Public key cannot be empty")
            
        if public_key_string not in self.accounts:
            self.add_account(public_key_string)
        return self.balances[public_key_string]

    def update_balance(self, public_key_string: str, amount: float) -> None:
        """
        Update the balance of an account.
        """
        if not isinstance(public_key_string, str):
            raise TypeError("Public key must be a string")
            
        if not public_key_string:
            raise ValueError("Public key cannot be empty")
            
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a number")
            
        if public_key_string not in self.accounts:
            self.add_account(public_key_string)
            
        self.balances[public_key_string] += amount
        
        # Ensure balance doesn't go negative (except for special cases like COINBASE)
        if self.balances[public_key_string] < 0 and public_key_string != "COINBASE":
            self.balances[public_key_string] = 0.0

    def account_exists(self, public_key_string: str) -> bool:
        """
        Check if an account exists in the model.
        """
        if not isinstance(public_key_string, str):
            raise TypeError("Public key must be a string")
            
        if not public_key_string:
            raise ValueError("Public key cannot be empty")
            
        return public_key_string in self.accounts