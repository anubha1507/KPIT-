class VehicleScan:
    def scan(self):
        print("Scanning vehicle")


class AdvancedScan(VehicleScan):
    def scan(self):
        print("Scanning vehicle with advanced diagnostics")


scan = VehicleScan()
advancedScan = AdvancedScan()

scan.scan()
advancedScan.scan()
