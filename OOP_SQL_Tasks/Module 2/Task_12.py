# Operator Overloading
# Create a Money class and implement +, -, ==, >, and < so two money objects can be compared and calculated.
class Money:
    def __init__(self,amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __sub__(self, other):
        return Money(self.amount - other.amount)

    def __eq__(self, other):
        return self.amount == other.amount

    def __gt__(self, other):
        return self.amount > other.amount

    def __lt__(self, other):
        return self.amount < other.amount

    def __str__(self):
        return f"${self.amount}"

money1 = Money(500)
money2 = Money(200)

print("Addition:", money1 + money2)
print("Substraction:", money1 - money2)
print(f"Equal: {money1 == money2}")
print(f"Greater: {money1 > money2}")
print(f"Less: {money1 < money2}")