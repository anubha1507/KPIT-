class Vehicle:
    def __init__(self, brand):
        self.brand = brand


# Engine is owned by the vehicle, so composition is a good choice.
class Engine:
    def start(self):
        print("Engine started")


class Car(Vehicle):
    def __init__(self, brand):
        super().__init__(brand)
        self.engine = Engine()

    def start(self):
        self.engine.start()
        print(self.brand, "car is ready")


car = Car("Toyota")
car.start()
