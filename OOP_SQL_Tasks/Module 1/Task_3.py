# Instance vs Class VariablesAdd a class variable company_name to Employee. 
# Create multiple employees and demonstrate the differencebetween instance and class variables.

class Employee:
    company_name = "Zentech solutions"
    def __init__(self,name,salary,department):
        self.name = name
        self.salary = salary
        self.department = department
    
    def employee_details(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Department:",self.department)
        print("Company:",self.company_name)


e1 = Employee("ABC",25000,"Frontend")
e2 = Employee("DEF",20000,"Backend")

e1.company_name = "Kenexai"

print("First employee:")
e1.employee_details()

print("Second employee:")
e2.employee_details()
