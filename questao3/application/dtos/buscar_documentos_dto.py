from dataclasses import dataclass


@dataclass
class BuscarDocumentosDTO:
    query: str
    quantidade_resultados: int = 5
