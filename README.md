# Payment Gateway LLD (Python)

A low-level design of a payment gateway system (like Razorpay or PayU), built in Python. It supports multiple payment methods, transaction tracking and refunds, and is easy to extend with new payment methods.

## Features

- Pay using UPI, Card, Net Banking or Wallet
- Each payment method validates its own details before paying
- Every attempt is saved as a transaction with a status: `INITIATED`, `SUCCESS`, `FAILED` or `REFUNDED`
- Refund a successful payment (failed or already refunded payments are rejected)
- Wallet payments deduct from the balance and fail cleanly if funds are low
- Add a new payment method by writing one class and adding one line to the factory, with no change to the gateway

## Design

```mermaid
classDiagram
    class PaymentMethod {
        <<abstract>>
        +get_name() str
        +validate() bool
        +pay(amount) bool
    }

    class UPIPayment {
        -upi_id: str
    }
    class CardPayment {
        -card_number: str
        -cvv: str
    }
    class NetBankingPayment {
        -bank_name: str
    }
    class WalletPayment {
        -balance: float
    }

    class PaymentMethodFactory {
        +METHODS: dict
        +create_method(method_type, details) PaymentMethod
    }

    class PaymentStatus {
        <<enumeration>>
        INITIATED
        SUCCESS
        FAILED
        REFUNDED
    }

    class Transaction {
        <<model>>
        +transaction_id: str
        +amount: float
        +method_name: str
        +status: PaymentStatus
    }

    class TransactionRepository {
        -transactions: dict
        +save(transaction)
        +find_by_id(transaction_id) Transaction
        +get_all() list
    }

    class PaymentGateway {
        <<singleton>>
        -_instance
        +repo: TransactionRepository
        +counter: int
        +make_payment(method, amount) Transaction
        +refund(transaction_id) Transaction
        +get_transaction(transaction_id) Transaction
    }

    PaymentMethod <|-- UPIPayment
    PaymentMethod <|-- CardPayment
    PaymentMethod <|-- NetBankingPayment
    PaymentMethod <|-- WalletPayment

    PaymentMethodFactory ..> PaymentMethod : creates
    PaymentGateway ..> PaymentMethod : uses
    PaymentGateway ..> Transaction : creates
    PaymentGateway --> TransactionRepository : has
    TransactionRepository o-- Transaction : stores
    Transaction --> PaymentStatus : has
```

## Design patterns used

| Pattern    | Where                                                                                  | Why                                                                                                             |
| ---------- | -------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Strategy   | `PaymentMethod` with `UPIPayment`, `CardPayment`, `NetBankingPayment`, `WalletPayment` | The gateway can process any payment method without knowing which one it is                                      |
| Factory    | `PaymentMethodFactory`                                                                 | Creates the right payment method from a type string in one place                                                |
| Repository | `TransactionRepository`                                                                | The only place that stores and finds transactions, so storage can be swapped later                              |
| Singleton  | `PaymentGateway`                                                                       | One shared gateway instance holding the repository and the id counter                                           |
| Facade     | `PaymentGateway`                                                                       | A simple entry point (`make_payment`, `refund`, `get_transaction`) that hides validation, processing and saving |
| Enum       | `PaymentStatus`                                                                        | Fixed set of statuses, which avoids typos in status strings                                                     |

## Project structure

```
paymentgateway/
├── main.py                          # demo and end-to-end checks
├── models/                          # PaymentStatus enum, Transaction
├── methods/                         # PaymentMethod (abstract) and the four implementations
├── factories/                       # PaymentMethodFactory
├── repository/                      # TransactionRepository
└── services/                        # PaymentGateway
```

## Payment flow

1. A payment method is created through `PaymentMethodFactory`.
2. `PaymentGateway.make_payment(method, amount)` creates a transaction with status `INITIATED`.
3. The method validates its own details. If validation fails, the status becomes `FAILED`.
4. Otherwise the method attempts the payment: `SUCCESS` if it goes through, `FAILED` if not (for example, low wallet balance).
5. The transaction is saved in the repository and returned.
6. `refund(transaction_id)` changes a `SUCCESS` transaction to `REFUNDED`.

## Example

```python
from factories.payment_method_factory import PaymentMethodFactory
from services.payment_gateway import PaymentGateway

gateway = PaymentGateway()

upi = PaymentMethodFactory.create_method("UPI", upi_id="pooja@upi")
txn = gateway.make_payment(upi, 500)
print(txn)
# Transaction(transaction_id='TXN0001', amount=500, method_name='UPI', status=<PaymentStatus.SUCCESS: 'SUCCESS'>)

gateway.refund(txn.transaction_id)
```

## Adding a new payment method

1. Create `methods/apple_pay_payment.py` with a class that extends `PaymentMethod` and implements `get_name`, `validate` and `pay`.
2. Add one entry to the `METHODS` dict in `PaymentMethodFactory`.

`PaymentGateway` stays unchanged.

## How to run

Requires Python 3.8 or higher. No external libraries.

```bash
python main.py
```

If every check passes, the output ends with `ALL TESTS PASSED`.

## Possible improvements

- Thread safety (a lock around the id counter and transaction updates) for simultaneous payments
- Idempotency keys so a retried request doesn't charge twice
- Retry logic and a fallback method when a payment fails
- Partial refunds
- Observer pattern to notify the merchant or user on status changes
- Real persistence (a database) in place of the in-memory repository
