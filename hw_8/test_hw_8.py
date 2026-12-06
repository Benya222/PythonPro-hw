from payment import BasicPayment
from decorators import CommissionDecorator, TaxDecorator, InsuranceDecorator, LoggingDecorator, NotificationDecorator



payment = BasicPayment(1000)


print('Commission -> Tax -> Insurance -> Logging -> Notification')
print('---------------------------------')
decorated1 = NotificationDecorator(
    LoggingDecorator(
        InsuranceDecorator(
            TaxDecorator(
                CommissionDecorator(payment)
            )
        )
    )
)

print(decorated1.get_description())
print(decorated1.get_amount())

print('=====================================================')

print('Insurance -> Tax -> Commission -> Logging -> Notification')
print('---------------------------------')
decorated2 = NotificationDecorator(
    LoggingDecorator(
        CommissionDecorator(
            TaxDecorator(
                InsuranceDecorator(payment)
            )
        )
    )
)

print(decorated2.get_description())
print(decorated2.get_amount())

