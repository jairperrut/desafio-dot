from dataclasses import dataclass
from questao3.domain.entities.documento import Documento


@dataclass
class ResultadoBusca:
    documento: Documento
    score: float
    ranking: int
    
    def __str__(self):
        return f"#{self.ranking} - Score: {self.score:.4f} - Doc: {self.documento.id}"
