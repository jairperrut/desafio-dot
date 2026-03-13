import pytest
import numpy as np
from typing import List
from questao3.domain.entities.documento import Documento
from questao3.domain.repositories.i_embedding_service import IEmbeddingService
from questao3.domain.repositories.i_vector_store import IVectorStore
from questao3.infrastructure.faiss_vector_store import FAISSVectorStore
from questao3.infrastructure.sentence_transformer_service import SentenceTransformerEmbeddingService


class MockEmbeddingService(IEmbeddingService):
    
    def __init__(self, dimensao: int = 384):
        self.dimensao = dimensao
    
    def gerar_embedding(self, texto: str) -> np.ndarray:
        # Usar hash para criar embedding determinístico
        hash_val = hash(texto)
        np.random.seed(abs(hash_val) % (2**32))
        return np.random.rand(self.dimensao).astype(np.float32)
    
    def gerar_embeddings_batch(self, textos: List[str]) -> np.ndarray:
        return np.array([self.gerar_embedding(texto) for texto in textos])


@pytest.fixture
def mock_embedding_service():
    return MockEmbeddingService(dimensao=384)


@pytest.fixture
def vector_store(mock_embedding_service):
    return FAISSVectorStore(dimensao=mock_embedding_service.dimensao)


@pytest.fixture
def documentos_exemplo():
    return [
        Documento(
            id="doc_001",
            conteudo="Python é uma linguagem de programação",
            metadados={"categoria": "programação"}
        ),
        Documento(
            id="doc_002",
            conteudo="JavaScript para desenvolvimento web",
            metadados={"categoria": "web"}
        ),
        Documento(
            id="doc_003",
            conteudo="Machine learning com Python",
            metadados={"categoria": "ia"}
        ),
    ]


@pytest.fixture
def documento_valido():
    return {
        "id": "doc_test_001",
        "conteudo": "Este é um documento de teste para validação",
        "metadados": {"categoria": "teste", "autor": "sistema"}
    }


@pytest.fixture
def embedding_service_real():
    return SentenceTransformerEmbeddingService(model_name="all-MiniLM-L6-v2")
