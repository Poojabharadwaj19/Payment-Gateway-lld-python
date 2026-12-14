from methods.payment_method import PaymentMethod


class CardPayment(PaymentMethod):
    def __init__(self, card_number: str, cvv: str):
        self.card_number = card_number
        self.cvv = cvv

    def get_name(self) -> str:
        return "CARD"

    def validate(self) -> bool:
        card_ok = len(self.card_number) == 16 and self.card_number.isdigit()
        cvv_ok = len(self.cvv) == 3 and self.cvv.isdigit()
        return card_ok and cvv_ok

    def pay(self, amount: float) -> bool:
        return True