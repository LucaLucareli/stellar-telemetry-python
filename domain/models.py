from dataclasses import dataclass
from enum import Enum

class CommunicationStatus(Enum):
    INACTIVE = 0
    ACTIVE = 1

@dataclass
class SensorReading:
    """
    Represents a single reading from the space mission sensors.
    """
    temperature: float
    energy: float
    communication: CommunicationStatus
