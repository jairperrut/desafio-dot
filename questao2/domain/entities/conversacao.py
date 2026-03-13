from dataclasses import dataclass, field
from typing import List, Dict
from questao2.domain.entities.mensagem import Mensagem


@dataclass
class Conversacao:
    mensagens: List[Mensagem] = field(default_factory=list)
    contexto: str = "Assistente especializado em Python"
    
    def adicionar_mensagem(self, mensagem: Mensagem) -> None:
        self.mensagens.append(mensagem)
    
    def obter_historico(self) -> List[Dict[str, str]]:
        return [
            {
                "tipo": msg.tipo,
                "conteudo": msg.conteudo,
                "timestamp": msg.timestamp.isoformat()
            }
            for msg in self.mensagens
        ]
