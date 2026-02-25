from functools import wraps

def log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Початок тренування")
        result = func(*args, **kwargs)
        print("Скінчило")
        return result
    return wrapper


class Person:
    def __init__(self, greet, teacher):
        self.greet = greet
        self.teacher = teacher


class Teacher(Person):
    def __init__(self, greet, teacher):
        super().__init__(greet, teacher)
        self.students = []

    @log
    def training(self):
        print("teacher is teaching")

    def add_student(self, student):
        if len(self.students) >= 2:
            raise Exception("too many students")
        self.students.append(student)


t = Teacher("big", "angry")

try:
    t.add_student("Volody")
    t.add_student("Wolodybro9")
    t.add_student("Yurka")
except Exception:
    print("Забагато")

t.training()










