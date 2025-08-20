import requests
from typing import List, Tuple

from blockchain.transaction.wallet import Wallet
from blockchain.utils.helpers import BlockchainUtils


def post_transaction(sender: Wallet, receiver: Wallet, amount: int, type: str) -> None:
    """
    Creates and posts a transaction to the blockchain node.

    """
    transaction = sender.create_transaction(receiver.public_key_string(), amount, type)
    url = "http://localhost:9050/api/v1/transaction/create/"
    payload = {"transaction": BlockchainUtils.encode(transaction)}

    try:
        response = requests.post(url, json=payload, timeout=15)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
        print(f"Success: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Failed to post transaction: {e}")


def load_wallets() -> Tuple[Wallet, Wallet, Wallet]:
    """
    Initializes and returns the required wallets.

    """
    john = Wallet()
    jane = Wallet()
    exchange = Wallet()

    jane.from_key("./keys/genesis_private_key.txt")
    john.from_key("./keys/staker_private_key.txt")

    return john, jane, exchange


def main() -> None:
    """Main function to simulate transaction flow."""
    john, jane, exchange = load_wallets()

    # Transactions processed in blocks (2 per block)
    transactions: List[Tuple[Wallet, Wallet, int, str]] = [
        (exchange, jane, 100, "EXCHANGE"),
        (exchange, john, 100, "EXCHANGE"),
        (exchange, john, 10, "EXCHANGE"),
        (john, john, 100, "STAKE"),  # Stake to become eligible for forging
        (jane, john, 1, "TRANSFER"),
        (jane, john, 1, "TRANSFER"),
        (jane, john, 1, "TRANSFER"),  # Left in pool if block size is 2
    ]

    print("Posting transactions...")
    for sender, receiver, amount, tx_type in transactions:
        post_transaction(sender, receiver, amount, tx_type)


if __name__ == "__main__":
    main()