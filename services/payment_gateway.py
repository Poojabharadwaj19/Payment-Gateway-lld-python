from methods.payment_method import PaymentMethod
from models.payment_status import PaymentStatus
from models.transaction import Transaction
from repository.transaction_repository import TransactionRepository


class PaymentGateway:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.repo = TransactionRepository()
            cls._instance.counter = 1
        return cls._instance

    def make_payment(self, method: PaymentMethod, amount: float) -> Transaction:
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")

        txn_id = f"TXN{self.counter:04d}"
        self.counter += 1
        txn = Transaction(txn_id, amount, method.get_name(), PaymentStatus.INITIATED)

        if not method.validate():
            txn.status = PaymentStatus.FAILED
        elif method.pay(amount):
            txn.status = PaymentStatus.SUCCESS
        else:
            txn.status = PaymentStatus.FAILED

        self.repo.save(txn)
        return txn

    def refund(self, transaction_id: str) -> Transaction:
        txn = self.repo.find_by_id(transaction_id)
        if txn.status != PaymentStatus.SUCCESS:
            raise ValueError("Only successful payments can be refunded")
        txn.status = PaymentStatus.REFUNDED
        self.repo.save(txn)
        return txn

    def get_transaction(self, transaction_id: str) -> Transaction:
        return self.repo.find_by_id(transaction_id)