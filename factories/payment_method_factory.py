from methods.payment_method import PaymentMethod
from methods.upi_payment import UPIPayment
from methods.card_payment import CardPayment
from methods.net_banking_payment import NetBankingPayment
from methods.wallet_payment import WalletPayment


class PaymentMethodFactory:
    METHODS = {
        "UPI": UPIPayment,
        "CARD": CardPayment,
        "NET_BANKING": NetBankingPayment,
        "WALLET": WalletPayment,
    }

    @staticmethod
    def create_method(method_type: str, **details) -> PaymentMethod:
        method_class = PaymentMethodFactory.METHODS.get(method_type.upper())
        if method_class is None:
            raise ValueError(f"Unsupported payment method: {method_type}")
        return method_class(**details)