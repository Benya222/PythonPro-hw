from person import Person
from descriptors import HourlyRateChecker, ScoreChecker

class Student(Person):
    avg_score = ScoreChecker()

    def __init__(self, name, lastname, age, email, group_number, courses, avg_score):
        super().__init__(name, lastname, age, email)
        self.group_number = group_number
        self.courses = courses
        self.avg_score = avg_score

    def __str__(self):
        return super().__str__() + f', Номер групи: {self.group_number}, Список курсів: ({", ".join(self.courses)}), Середній бал: {self.avg_score}'

    def __lt__(self, other):
        if not isinstance(other, Student):
            raise TypeError('Object should be of type Student')

        return  self.avg_score < other.avg_score

class Teacher(Person):
    hourly_rate = HourlyRateChecker()

    def __init__(self, name, lastname, age, email, specialization, experience, hourly_rate):
        super().__init__(name, lastname, age, email)
        self.specialization = specialization
        self.experience = experience
        self.hourly_rate = hourly_rate

    def __str__(self):
        return super().__str__() + f', Спеціалізація: {self.specialization}, Досвід роботи(у роках): {self.experience}, Погодинна ставка: {self.hourly_rate}'

    def __lt__(self, other):
        if not isinstance(other, Teacher):
            raise TypeError('Object should be of type Teacher')

        return self.experience < other.experience


class Administrator(Person):
    def __init__(self, name, lastname, age, email, post, access_level):
        super().__init__(name, lastname, age, email)
        self.post = post
        self.access_level = access_level

    def __str__(self):
        return super().__str__() + f'Посада: {self.post}, Рівень доступу: {self.access_level}'
























