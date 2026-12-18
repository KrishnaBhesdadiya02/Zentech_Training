# init ConstructorCreate an Employee class with name, salary, and department. Initialize them using init().
class Employee:
    def __init__(self,name,salary,department):
        self.name = name
        self.salary = salary
        self.department = department

    def employee_details(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Department:",self.department)

e1 = Employee("ABC",25000,"Frontend")
e2 = Employee("DEF",20000,"Backend")
print("First employee:")
e1.employee_details()
print("Second employee:")
e2.employee_details()