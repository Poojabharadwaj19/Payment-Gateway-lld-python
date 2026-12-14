from abc import ABC, abstractmethod


class PaymentMethod(ABC):

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def validate(self) -> bool:
        pass

    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass