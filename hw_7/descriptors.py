class PositiveNumber:
    def __set_name__(self, owner: object, name: str):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if value <= 0:
            raise AttributeError('Positive number should be greater than 0')

        instance.__dict__[self.name] = value

class NotEmptyChecker:
    def __set_name__(self, owner: object, name: str):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if not value:
            raise ValueError(f"{self.name.title()} cannot be empty")

        instance.__dict__[self.name] = value

class EmailChecker:
    def __set_name__(self, owner: object, name: str):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if not value:
            raise ValueError("Email cannot be empty")

        if value.count("@") == 1:
            instance.__dict__[self.name] = value
        else:
            raise ValueError("Email must contain only one @")
