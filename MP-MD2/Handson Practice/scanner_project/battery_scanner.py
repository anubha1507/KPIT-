from .scanner import Scanner


class BatteryScanner(Scanner):
    def scan(self):
        return "Battery status: Healthy"
