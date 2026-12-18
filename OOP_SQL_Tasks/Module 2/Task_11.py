# Magic Methods
# Create a Product class and implement str(), repr(), and eq(). Compare two products and display them properly.
class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"Person:[Name:{self.name}, Price:{self.price}]"

    def __repr__(self):
        return f"Person({self.name},{self.price})"

    def __eq__(self, other):
        return self.name == other.name and self.price == other.price

p1 = Product("Mobile",49999)
p2 = Product("Mobile",49999)

print(p1)
print(repr(p1))
print(p1 == p2)