from scanner_project.engine_scanner import EngineScanner
from scanner_project.diagnostic_service import DiagnosticService


service = DiagnosticService(EngineScanner())
service.runDiagnostics()
