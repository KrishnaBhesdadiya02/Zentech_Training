# InheritanceCreate Person as a parent class with Student and Teacher child classes. 
# Give Person common attributes and let eachchild have its own method.
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name,age)
        self.course = course

    def display_student(self):
        print(f"{self.name} is studying {self.course}.")

class Teacher(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject = subject

    def display_teacher(self):
        print(f"{self.name} is teaching {self.subject}.")


p1 = Person("Krishna",20)
p1.display_person()
s1 = Student("Hery",12, "Std:6")
s1.display_student()
t1 = Teacher("Daksha",33,"Maths")
t1.display_teacher()