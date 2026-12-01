from scanner_project.battery_scanner import BatteryScanner
from scanner_project.diagnostic_service import DiagnosticService


service = DiagnosticService(BatteryScanner())
service.runDiagnostics()
