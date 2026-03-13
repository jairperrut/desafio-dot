from abc import ABC, abstractmethod
from typing import List, Tuple
import numpy as np
from questao3.domain.entities.documento import Documento


class IVectorStore(ABC):
    @abstractmethod
    def adicionar_embeddings(self, embeddings: np.ndarray, documentos: List[Documento]) -> None:
        pass
    
    @abstractmethod
    def buscar_similares(self, query_embedding: np.ndarray, k: int = 5) -> List[Tuple[int, float]]:
        pass
    
    @abstractmethod
    def obter_documento(self, indice: int) -> Documento:
        pass
    
    @abstractmethod
    def salvar(self, caminho: str) -> None:
        pass
    
    @abstractmethod
    def carregar(self, caminho: str) -> None:
        pass
