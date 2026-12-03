from person_subclasses import Student, Teacher, Administrator

student1 = Student('Mike', 'Mikeson', 19, 'mike@gmail.com', 3, ['Python', 'Java', 'Ruby'], 85)
student2 = Student('John', 'Johnson', 17, 'john@gmail.com', 2, ['JavaScript', 'React'], 98)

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

print('\n=== Порівняння студентів(середній бал) ===')
print(student1)
print(student2)
print(f'{student1.name} < {student2.name} це {student1 < student2}')
print(f'{student2.name} < {student1.name} це {student2 < student1}')

print('\n=== Порівняння викладачів(досвід роботи.) ===')
teacher1 = Teacher('Thor', 'Odinson', 5272, 'thor@gmail.com', 'Python Developer', 3152, 1500)
teacher2 = Teacher('Liam', 'Carter', 34, 'liam@gmail.com', 'Python Developer', 6, 400)
print(teacher1)
print(teacher2)

print(f'{teacher1.name} < {teacher2.name} це {teacher1 < teacher2}')
print(f'{teacher2.name} < {teacher1.name} це {teacher2 < teacher1}')