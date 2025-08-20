
import os
from typing import Any, Dict, List

from ..block.block import Block
from .transaction import Transaction
from ..utils.helpers import BlockchainUtils

from eth_keys import keys
from eth_utils import decode_hex


class Wallet:
    """Represents a wallet in the blockchain system."""

    def __init__(self) -> None:
        """Initialize a new wallet with a random private key."""
        self.key_pair = keys.PrivateKey(os.urandom(32))

    def from_key(self, file_path: str) -> None:
        """
        Load a private key from a file.
        
        """
        if not isinstance(file_path, str):
            raise TypeError("File path must be a string")
            
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Key file not found: {file_path}")
            
        try:
            with open(file_path, "r") as key_file:
                key_hex = key_file.read().strip()
                self.key_pair = keys.PrivateKey(decode_hex(key_hex))
        except Exception as e:
            raise ValueError(f"Invalid key file: {e}")

    def sign(self, data: Dict[str, Any]) -> str:
        """
        Sign data with the wallet's private key.
        
        """
        if not isinstance(data, dict):
            raise TypeError("Data must be a dictionary")
            
        data_hash = BlockchainUtils.hash(data)
        signature = self.key_pair.sign_msg(data_hash)
        return str(signature)

    @staticmethod
    def signature_valid(data: Dict[str, Any], signature: str, public_key_string: str) -> bool:
        """
        Verify a signature.
        
        """
        if not isinstance(data, dict):
            raise TypeError("Data must be a dictionary")
            
        if not isinstance(signature, str):
            raise TypeError("Signature must be a string")
            
        if not isinstance(public_key_string, str):
            raise TypeError("Public key must be a string")
            
        # Coinbase transactions have a special signature
        if public_key_string == 'COINBASE':
            return True

        try:
            signature_bytes = decode_hex(signature)
            signature_obj = keys.Signature(signature_bytes)

            data_hash = BlockchainUtils.hash(data)
            public_key = keys.PublicKey(decode_hex(public_key_string))

            is_valid = public_key.verify_msg(data_hash, signature_obj)
            return is_valid
        except Exception:
            return False

    def public_key_string(self) -> str:
        """
        Get the public key as a string.
        
        """
        public_key = self.key_pair.public_key
        return public_key.to_hex()

    def create_coinbase_transaction(self, receiver: str, amount: float, type: str) -> Transaction:
        """
        Create a coinbase transaction.
        
        """
        if not isinstance(receiver, str):
            raise TypeError("Receiver must be a string")
            
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a number")
            
        if amount < 0:
            raise ValueError("Amount must be non-negative")
            
        if not isinstance(type, str):
            raise TypeError("Type must be a string")
            
        if not type:
            raise ValueError("Type cannot be empty")
            
        transaction = Transaction("COINBASE", receiver, amount, type)
        signature = self.sign(transaction.payload())
        transaction.sign(signature)
        return transaction
    
    def create_transaction(self, receiver: str, amount: float, type: str) -> Transaction:
        """
        Create a transaction.
        
        """
        if not isinstance(receiver, str):
            raise TypeError("Receiver must be a string")
            
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a number")
            
        if amount < 0:
            raise ValueError("Amount must be non-negative")
            
        if not isinstance(type, str):
            raise TypeError("Type must be a string")
            
        if not type:
            raise ValueError("Type cannot be empty")
            
        transaction = Transaction(self.public_key_string(), receiver, amount, type)
        signature = self.sign(transaction.payload())
        transaction.sign(signature)
        return transaction

    def create_block(self, transactions: List[Transaction], last_hash: str, block_height: int) -> Block:
        """
        Create a block.
        
        """
        if not isinstance(transactions, list):
            raise TypeError("Transactions must be a list")
            
        if not isinstance(last_hash, str):
            raise TypeError("Last hash must be a string")
            
        if not isinstance(block_height, int):
            raise TypeError("Block height must be an integer")
            
        if block_height < 0:
            raise ValueError("Block height must be non-negative")
            
        block = Block(transactions, last_hash, self.public_key_string(), block_height)
        signature = self.sign(block.payload())
        block.sign(signature)
        return block