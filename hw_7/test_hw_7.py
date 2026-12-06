from person_subclasses import Student, Teacher, Administrator
from learning_system import StudyGroup, CoursePlan, StudyPlan

student1 = Student('Mike', 'Mikeson', 19, 'mike@gmail.com', 3, ['Python', 'Java', 'Ruby'], 85)
student2 = Student('John', 'Johnson', 17, 'john@gmail.com', 2, ['JavaScript', 'React'], 98)
student3 = Student('Dan', 'Danson', 29, 'dan@gmail.com', 1, ['Python'], 63)
teacher1 = Teacher('Thor', 'Odinson', 5272, 'thor@gmail.com', 'Python Developer', 3152, 1500)
teacher2 = Teacher('Liam', 'Carter', 34, 'liam@gmail.com', 'Python Developer', 6, 400)

print(student1)
print('\n=== Перевірка дескрипторів ===')
try:
    Student('', 'Mikeson', 19, 'mike@gmail.com', 3, ['Python', 'Java', 'Ruby'], 85)
except Exception as e:
    print(e)

try:
    Student('Mike', 'Mikeson', -19, 'mike@gmail.com', 3, ['Python', 'Java', 'Ruby'], 85)
except Exception as e:
    print(e)

try:
    Student('Mike', 'Mikeson', 19, 'mike@gmai@l.com', 3, ['Python', 'Java', 'Ruby'], 85)
except Exception as e:
    print(e)

try:
    Student('Mike', 'Mikeson', 19, 'mikegmai@l.com', 3, ['Python', 'Java', 'Ruby'], 110)
except Exception as e:
    print(e)    

try:
    Teacher('Liam', 'Carter', 34, 'liam@gmail.com', 'Python Developer', 6, 95)
except Exception as e:
    print(e)  


print('\n=== Порівняння студентів(середній бал) ===')
print(student1)
print(student2)
print(f'{student1.name} < {student2.name} це {student1 < student2}')
print(f'{student2.name} < {student1.name} це {student2 < student1}')

print('\n=== Порівняння викладачів(досвід роботи.) ===')
print(teacher1)
print(teacher2)

print(f'{teacher1.name} < {teacher2.name} це {teacher1 < teacher2}')
print(f'{teacher2.name} < {teacher1.name} це {teacher2 < teacher1}')

print('\n===============================================')
group1 = StudyGroup([student1, student2], teacher1)
course_plan = CoursePlan('Python-backend', 30, ['OOP', 'Django', 'Database', 'Web development'])
study_plan = StudyPlan(['PythonPro', 'SQLite', 'PosgresSQL', 'CI/CD'])

group1_cloned = group1.clone()

print('=== Original(StudyGroup) ===')
print(group1)

print('\n=== Cloned(StudyGroup) ===')
print(group1_cloned)

group1_cloned.students.append(student3)
group1_cloned.students[1].name = 'David'
print('\n================================')
print('== Доданий студент у Cloned   ==')
print("== Змінено ім'я Jhon на David ==")
print('================================')

print('\n=== Original(StudyGroup) ===')
print(group1)

print('\n=== Cloned(StudyGroup) ===')
print(group1_cloned)





