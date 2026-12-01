class Engine:
    def start(self):
        print("Engine started")


class Vehicle:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()
        print("Vehicle ready")


vehicle = Vehicle()
vehicle.start()
