from dataclasses import dataclass
from models.payment_status import PaymentStatus


@dataclass
class Transaction:
    transaction_id: str
    amount: float
    method_name: str
    status: PaymentStatus