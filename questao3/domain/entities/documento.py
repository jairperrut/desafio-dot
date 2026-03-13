from dataclasses import dataclass, field
from typing import Dict


@dataclass
class Documento:
    id: str
    conteudo: str
    metadados: Dict[str, str] = field(default_factory=dict)
    
    def __post_init__(self):
        if not self.conteudo or len(self.conteudo.strip()) == 0:
            raise ValueError("Conteúdo do documento não pode ser vazio")
        
        if not self.id:
            raise ValueError("ID do documento é obrigatório")
