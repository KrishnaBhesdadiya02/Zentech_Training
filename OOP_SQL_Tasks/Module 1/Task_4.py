# Instance, Class & Static MethodsAdd display_info() as an instance method, change_company() as a class method,
# and is_valid_salary() as a staticmethod to Employee.
class Employee:
    company_name = "Zentech solutions"
    def __init__(self,name,salary,department):
        self.name = name
        self.salary = salary
        self.department = department

    #instance method
    def employee_details(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Department:",self.department)
        print("Company:",self.company_name)

    #class method
    @classmethod
    def change_company(cls,new_company):
        cls.company_name = new_company

    #static method
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0

e1 = Employee("ABC",25000,"Frontend")
e2 = Employee("DEF",20000,"Backend")

e1.employee_details()
e2.change_company("Kenexai")

print("After changing company...")
e2.employee_details()

print("Is 5000 valid salary:",Employee.is_valid_salary(5000))
print("Is -1000 valid salary:",Employee.is_valid_salary(-1000))
