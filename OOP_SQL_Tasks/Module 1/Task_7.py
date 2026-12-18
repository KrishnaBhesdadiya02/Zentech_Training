# super()Create Employee → Developer → SeniorDeveloper and use super() to initialize parent attributes.
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

class Developer(Employee):
    def __init__(self,name,salary,programing_language):
        super().__init__(name,salary)
        self.programing_language = programing_language

class SeniorDeveloper(Developer):
    def __init__(self, name, salary, programing_language, experience):
        super().__init__(name, salary, programing_language)
        self.experience = experience

    def display_details(self):
        print("Employee Name:",self.name)
        print("Salary:",self.salary)
        print("Programing language:",self.programing_language)
        print("Experience:",self.experience)

senior = SeniorDeveloper("Shrey",80000,"Python","10+")
senior.display_details()