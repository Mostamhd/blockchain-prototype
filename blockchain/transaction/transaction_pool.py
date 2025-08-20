from typing import List

from .transaction import Transaction


class TransactionPool:
    """Manages the pool of pending transactions."""

    def __init__(self) -> None:
        """Initialize the transaction pool."""
        self.transactions: List[Transaction] = []

    def add_transaction(self, transaction: Transaction) -> None:
        """
        Add a transaction to the pool.
        
        """
        if not isinstance(transaction, Transaction):
            raise TypeError("Transaction must be a Transaction object")
            
        if not self.transaction_exists(transaction):
            self.transactions.append(transaction)

    def transaction_exists(self, transaction: Transaction) -> bool:
        """
        Check if a transaction exists in the pool.
        
        """
        if not isinstance(transaction, Transaction):
            raise TypeError("Transaction must be a Transaction object")
            
        for pool_transaction in self.transactions:
            if pool_transaction.equals(transaction):
                return True
        return False

    def remove_from_pool(self, transactions: List[Transaction]) -> None:
        """
        Remove transactions from the pool.
        
        """
        if not isinstance(transactions, list):
            raise TypeError("Transactions must be a list")
            
        # Validate that all items are Transaction objects
        for transaction in transactions:
            if not isinstance(transaction, Transaction):
                raise TypeError("All items must be Transaction objects")
        
        new_pool_transactions = []
        for pool_transaction in self.transactions:
            should_remove = False
            for transaction in transactions:
                if pool_transaction.equals(transaction):
                    should_remove = True
                    break
            if not should_remove:
                new_pool_transactions.append(pool_transaction)
        self.transactions = new_pool_transactions

    def forging_required(self) -> bool:
        """
        Check if forging is required (at least 2 transactions in pool).
        
        """
        return len(self.transactions) >= 2

    def get_transaction_count(self) -> int:
        """
        Get the number of transactions in the pool.
        """
        return len(self.transactions)

    def clear(self) -> None:
        """
        Clear all transactions from the pool.
        """
        self.transactions.clear()