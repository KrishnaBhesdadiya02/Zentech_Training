# Classes & ObjectsCreate a Student class with name, age, and course. Create 3 objects and display their information.
class Student:
    name = "Krishna"
    age = 20
    course = "B.Tech CSE"

    def student_details(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Course:",self.course)

print("Student 1:")
student1 = Student()
student1.student_details()

print("Student 2:")
student2 = Student()
student2.student_details()

print("Student 3:")
student3 = Student()
student3.student_details()