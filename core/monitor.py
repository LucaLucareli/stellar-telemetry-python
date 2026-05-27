from typing import List, Optional
from domain.models import SensorReading, CommunicationStatus

class SpaceMissionMonitor:
    """
    Handles the business logic and state for the Space Mission Monitor.
    """
    
    def __init__(self):
        self.history: List[SensorReading] = []

    def add_reading(self, reading: SensorReading) -> None:
        """Adds a new reading to the history."""
        self.history.append(reading)

    def get_last_reading(self) -> Optional[SensorReading]:
        """Returns the last reading if the history is not empty."""
        if not self.history:
            return None
        return self.history[-1]

    def get_history(self) -> List[SensorReading]:
        """Returns the full history of readings."""
        return self.history

    def analyze_reading(self, reading: SensorReading) -> List[str]:
        """
        Analyzes the sensor reading against business rules.
        Returns a list of alert messages.
        """
        alerts = []
        
        if reading.temperature > 80:
            alerts.append(f"Alerta de superaquecimento (Temperatura: {reading.temperature:.2f}ºC)")
            
        if reading.energy < 20:
            alerts.append(f"Economia de energia (Bateria em {reading.energy:.2f}%)")
            
        if reading.communication == CommunicationStatus.INACTIVE:
            alerts.append("Falha de comunicação (Sinal perdido)")
            
        return alerts
