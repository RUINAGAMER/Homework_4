class Course:
    def __init__(self, name):
        self.name = name

class Student:
    def __init__(self, name):
        self.name = name
    def join_course(self, course):
        print(f"{self.name} joined {course.name}")

course1 = Course("Super Python Proggraming")

student1 = Student("Kurulo")

student1.join_course(course1)