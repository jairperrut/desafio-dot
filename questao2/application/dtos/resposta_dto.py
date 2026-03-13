from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class RespostaDTO:
    texto: str
    timestamp: datetime = field(default_factory=datetime.now)
