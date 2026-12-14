from models.transaction import Transaction


class TransactionRepository:
    def __init__(self):
        self.transactions = {}   # transaction_id -> Transaction

    def save(self, transaction: Transaction):
        self.transactions[transaction.transaction_id] = transaction

    def find_by_id(self, transaction_id: str) -> Transaction:
        transaction = self.transactions.get(transaction_id)
        if transaction is None:
            raise ValueError(f"Transaction {transaction_id} not found")
        return transaction

    def get_all(self) -> list:
        return list(self.transactions.values())