from methods.payment_method import PaymentMethod


class WalletPayment(PaymentMethod):
    def __init__(self, balance: float):
        self.balance = balance

    def get_name(self) -> str:
        return "WALLET"

    def validate(self) -> bool:
        return self.balance > 0

    def pay(self, amount: float) -> bool:
        if self.balance >= amount:
            self.balance -= amount
            return True
        return False