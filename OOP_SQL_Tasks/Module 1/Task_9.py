# Data ClassesConvert a normal Product class into a Python @dataclass with name, price, and quantity.
from dataclasses import dataclass

@dataclass
class Product:
    name : str
    price : float
    quantity : int

p1 = Product("ABC",100.0,5)
p2 = Product("DEF",150.0,8)
print("Product 1:")
print(p1)
print("Product 2:")
print(p2)