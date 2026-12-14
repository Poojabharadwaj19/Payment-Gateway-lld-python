from methods.payment_method import PaymentMethod


class NetBankingPayment(PaymentMethod):
    def __init__(self, bank_name: str):
        self.bank_name = bank_name

    def get_name(self) -> str:
        return "NET_BANKING"

    def validate(self) -> bool:
        return self.bank_name.strip() != ""

    def pay(self, amount: float) -> bool:
        return True