from scanner_project import EngineScanner, BatteryScanner
from scanner_project.diagnostic_service import DiagnosticService


scanners = [EngineScanner(), BatteryScanner()]

for scanner in scanners:
    service = DiagnosticService(scanner)
    service.runDiagnostics()
