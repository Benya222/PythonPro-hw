from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self):
        pass

class BasicPayment(Payment):
    def __init__(self, amount):
        self.amount = amount

    def get_amount(self):
        return self.amount

    def get_description(self):
        return 'Звичайна оплата'

    def process(self):
        return "Платіж оброблено"

