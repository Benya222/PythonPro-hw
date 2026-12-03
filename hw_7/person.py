from descriptors import PositiveNumber, EmailChecker, NotEmptyChecker

class Person:
    name = NotEmptyChecker()
    lastname = NotEmptyChecker()
    age = PositiveNumber()
    email = EmailChecker()

    def __init__(self, name, lastname, age, email):
        self.name = name
        self.lastname = lastname
        self.age = age
        self.email = email


    def __str__(self):
        return f"Им'я: {self.name}, Прізвище: {self.lastname}, Вік: {self.age}, Пошта: {self.email}"












