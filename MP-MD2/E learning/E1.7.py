class Car:
    def start(self):
        print("Car started")


class Bike:
    def start(self):
        print("Bike started")


vehicles = [Car(), Bike()]

for vehicle in vehicles:
    vehicle.start()
