

from typing import List
import numpy as np
from sentence_transformers import SentenceTransformer

from questao3.domain.repositories.i_embedding_service import IEmbeddingService


class SentenceTransformerEmbeddingService(IEmbeddingService):
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        print(f"🤖 Carregando modelo de embeddings: {model_name}...")
        self._model = SentenceTransformer(model_name)
        self._dimensao = self._model.get_sentence_embedding_dimension()
        print(f"✅ Modelo carregado! Dimensão dos embeddings: {self._dimensao}")
    
    def gerar_embedding(self, texto: str) -> np.ndarray:
        return self._model.encode(texto, convert_to_numpy=True)
    
    def gerar_embeddings_batch(self, textos: List[str]) -> np.ndarray:
        return self._model.encode(textos, convert_to_numpy=True, show_progress_bar=True)
    
    @property
    def dimensao(self) -> int:
        return self._dimensao
