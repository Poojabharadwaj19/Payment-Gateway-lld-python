from methods.payment_method import PaymentMethod


class UPIPayment(PaymentMethod):
    def __init__(self, upi_id: str):
        self.upi_id = upi_id

    def get_name(self) -> str:
        return "UPI"

    def validate(self) -> bool:
        return "@" in self.upi_id

    def pay(self, amount: float) -> bool:
        return True