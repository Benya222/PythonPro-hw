from payment import BasicPayment

class PaymentDecorator:
    def __init__(self, payment):
        self.payment = payment

    def get_amount(self):
        return self.payment.get_amount()

    def get_description(self):
        return self.payment.get_description()

    def process(self):
        return self.payment.process()


class CommissionDecorator(PaymentDecorator):
    def get_amount(self):
        return self.process()

    def get_description(self):
        return self.payment.get_description() + ' + комісія 2%'

    def process(self):
        return self.payment.get_amount() * 1.02


class TaxDecorator(PaymentDecorator):
    def get_amount(self):
        return self.process()
    def get_description(self):
        return self.payment.get_description() + ' + податок 5%'

    def process(self):
        return self.payment.get_amount() * 1.05


class InsuranceDecorator(PaymentDecorator):
    def get_amount(self):
        return self.process()
    def get_description(self):
        return self.payment.get_description() + ' + страхування 20грн'

    def process(self):
        return self.payment.get_amount() + 20


class LoggingDecorator(PaymentDecorator):
    def get_amount(self):
        return self.process()

    def process(self):
        print("Почалася обробка платежу...")
        processing = self.payment.get_amount()
        print(f"Сума платежу: {processing}")
        print("Обробка закінчилася")
        return processing

class NotificationDecorator(PaymentDecorator):
    def get_amount(self):
        return self.process()

    def process(self):
        processing = self.payment.process()
        print(f'Знятно {processing} грн')
        return processing



payment = BasicPayment(1000)

result = NotificationDecorator(
    LoggingDecorator(
        InsuranceDecorator(
            TaxDecorator(
                CommissionDecorator(payment)
                )
            )
        )
    )

print(result.get_description())
result.get_amount()