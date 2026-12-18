# CompositionCreate Car containing an Engine object. Car should use composition instead of inheriting from Engine.
class Engine:
    def __init__(self,engine_type):
        self.engine_type = engine_type

    def engine_start(self):
        print(f"{self.engine_type} Engine Started.")

class Car:
    def __init__(self,brand,engine):
        self.brand = brand
        self.engine = engine

    def start_car(self):
        print(f"{self.brand} Car started.")
        self.engine.engine_start()
        print("Car is ready to drive!")

e1 = Engine("Petrol")
c1 = Car("Audi",e1)
c1.start_car()