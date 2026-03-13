from abc import ABC, abstractmethod
from typing import List
import numpy as np


class IEmbeddingService(ABC):
    @abstractmethod
    def gerar_embedding(self, texto: str) -> np.ndarray:
        pass
    
    @abstractmethod
    def gerar_embeddings_batch(self, textos: List[str]) -> np.ndarray:
        pass
