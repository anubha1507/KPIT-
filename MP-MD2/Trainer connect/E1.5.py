class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start(self):
        print(self.brand, self.model, "vehicle started")


class ElectricVehicle(Vehicle):
    def start(self):
        print(self.brand, self.model, "electric motor started")


vehicle = Vehicle("Toyota", "Camry")
electricVehicle = ElectricVehicle("Tesla", "Model 3")

vehicle.start()
electricVehicle.start()
