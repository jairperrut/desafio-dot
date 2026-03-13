from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Mensagem:
    conteudo: str
    tipo: str
    timestamp: datetime = field(default_factory=datetime.now)
    
    def __post_init__(self):
        if self.tipo not in ['user', 'assistant', 'system']:
            raise ValueError("Tipo de mensagem deve ser 'user', 'assistant' ou 'system'")
        
        if not self.conteudo or len(self.conteudo.strip()) == 0:
            raise ValueError("Conteúdo da mensagem não pode ser vazio")
