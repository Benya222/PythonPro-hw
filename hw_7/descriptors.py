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


class ScoreChecker:
    def __set_name__(self, owner: object, name: str):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.__dict__[self.name]    

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError('Score should be greater than 0')

        if value > 100:
            raise ValueError('Max score is 100')

        instance.__dict__[self.name] = value


class AgeChecker:
    def __set_name__(self, owner: object, name: str):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.__dict__[self.name]    

    def __set__(self, instance, value):
        if value <= 6:
            raise ValueError('Age should be greater than 6')

        instance.__dict__[self.name] = value


class HourlyRateChecker:
    def __set_name__(self, owner: object, name: str):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self

        return instance.__dict__[self.name]    

    def __set__(self, instance, value):
        if value < 100:
            raise ValueError('Hourly rate should be at least 100')

        instance.__dict__[self.name] = value



