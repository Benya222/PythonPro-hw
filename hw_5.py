class BankAccount:

    def __init__(self, owner, account_number):
        self.owner = owner
        self.account_number = account_number
        self.__balance = 0

    def get_balance(self):
        return self.__balance

    def _set_balance(self, amount):
        self.__balance = amount

    def deposit(self, amount):
        if amount <= 0:
            return (False, 'Сума менша або дорівнює нулю')

        self.__balance += amount
        return (True, 'success')

    def withdraw(self, amount):
        if amount <= 0:
            return (False, 'Сума менша або дорівнює нулю')

        if amount > self.__balance:
            return (False, 'Не вистачає коштів')

        self.__balance -= amount
        return (True, 'success')

    def transfer(self, other_account, amount):
        if other_account.account_number == self.account_number:
            return (False, 'Не можна переказувати гроші на свій же акаунт')

        if amount <= 0:
            return (False, 'Сума менша або дорівнює нулю')

        withdrawing = self.withdraw(amount)
        if not withdrawing[0]:
            return withdrawing

        adding = other_account.deposit(amount)
        if not adding[0]:
            return adding

        return (True, 'success')

    def __str__(self):
        return f"Власник: {self.owner}, Номер рахунку: {self.account_number}, Поточний баланс: {self.__balance}"

    def __eq__(self, other_acc):
        if not isinstance(other_acc, BankAccount):
            raise ValueError("об'єкт BankAccount можна порівнювати лише з об'єктом BankAccount") 

        return self.account_number == other_acc.account_number

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            raise ValueError("об'єкт BankAccount можна порівнювати лише з об'єктом BankAccount")
        
        return self.__balance < other.get_balance()

    def __enter__(self):
        print('До -> '+ str(self))
        print('------------')
        return self

    def __exit__(self, exc_type, exc, tb):
        print('------------')
        print('Після -> ' + str(self))


class SavingAccount(BankAccount):
    def __init__(self, owner, account_number, interest_rate):
        super().__init__(owner, account_number)
        self.interest_rate = interest_rate

    def add_interest(self):
        balance = self.get_balance()
        adding_amount = (balance * self.interest_rate) / 100
        self.deposit(adding_amount)
        return (True, 'success')

    def __str__(self):
        return super().__str__() + f", Відсоткова ставка: {self.interest_rate}"


class BusinessAccount(BankAccount):
    def __init__(self, owner, account_number, credit_limit):
        super().__init__(owner, account_number)
        self.credit_limit = credit_limit

    def withdraw(self, amount):
        full_balance = self.get_balance() + self.credit_limit

        if amount > full_balance:
            return (False, 'Не вистачає грошей')


        current_balance = self.get_balance() - amount
        self._set_balance(current_balance)
        
        return (True, 'success')

    def __str__(self):
        return super().__str__() + f', Кредитний ліміт: {self.credit_limit}'







bank_acc1 = BankAccount('bank1', 1)
bank_acc2 = BankAccount('bank2', 2)

saving_acc1 = SavingAccount('saving1', 3, 5)
saving_acc1.deposit(10000)

business_acc1 = BusinessAccount('business1', 4, 4500)

print('==== Поповнення ====')
with bank_acc1:
    print(bank_acc1.deposit(20193))
print("\n*** Від'ємна сума ***")
with bank_acc1:
    print(bank_acc1.deposit(-1818))

print('\n==== Зняття ====')
with bank_acc1:
    print(bank_acc1.withdraw(5000))
print("\n*** Не вистачає коштів ***")
with bank_acc1:
    print(bank_acc1.withdraw(100000))

print('\n==== Переказ ====')
with bank_acc1:
    with bank_acc2:
        print(bank_acc1.transfer(bank_acc2, 5000))

print("\n*** Той самий рахунок ***")
with bank_acc1:
    with bank_acc2:
        print(bank_acc1.transfer(bank_acc1, 5000))

print('\n==== Нарахування відсотків ====')
with saving_acc1:
    print(saving_acc1.add_interest())

print('\n==== Платежі в межах доступного кредитного ліміту ====')
with business_acc1:
    print(business_acc1.withdraw(4000))
print("\n*** Не вистачає коштів ***")
with business_acc1:
    print(business_acc1.withdraw(1000))

print('\n==== Порівняння рахунків ====')
print(str(bank_acc1))
print(str(bank_acc2))
print(f"{bank_acc1.owner} == {bank_acc2.owner} це {bank_acc1 == bank_acc2}")
print(f"{bank_acc1.owner} == {bank_acc1.owner} це {bank_acc1 == bank_acc1}")
print(f"{bank_acc1.owner} < {bank_acc2.owner} це {bank_acc1 < bank_acc2}")
print(f"{bank_acc2.owner} < {bank_acc1.owner} це {bank_acc2 < bank_acc1}")
