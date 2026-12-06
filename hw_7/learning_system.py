from copy import deepcopy

class Cloning:
    def clone(self):
        return deepcopy(self)


class StudyGroup(Cloning):
    def __init__(self, students, teacher):
        self.students = students
        self.teacher = teacher

    def __str__(self):
        str_students = [str(student) for student in self.students]
        return 'Teacher\n-----------\n'+str(self.teacher)+f'\n-----------\nStudents\n-----------\n--> {'\n--> '.join(str_students)}'


class CoursePlan(Cloning):
    def __init__(self, title, hours, topics):
        self.title = title
        self.hours = hours
        self.topics = topics

class StudyPlan(Cloning):
    def __init__(self, courses):
        self.courses = courses
        





 