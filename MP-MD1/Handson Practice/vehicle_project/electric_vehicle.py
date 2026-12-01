from .vehicle import Vehicle


class ElectricVehicle(Vehicle):
    def __init__(self, make, model, year, batteryCapacity):
        super().__init__(make, model, year)
        self.batteryCapacity = batteryCapacity
        self._chargeLevel = 0

    @property
    def chargeLevel(self):
        return self._chargeLevel

    @chargeLevel.setter
    def chargeLevel(self, value):
        if value < 0 or value > 100:
            raise ValueError("Charge level must be between 0 and 100")
        self._chargeLevel = value

    @property
    def availableRange(self):
        return self.batteryCapacity * self.chargeLevel / 100

    def __repr__(self):
        return (
            f"ElectricVehicle(make={self.make}, model={self.model}, "
            f"year={self.year}, batteryCapacity={self.batteryCapacity})"
        )
