from typing import Tuple
from questao3.application.use_cases.indexar_documentos_use_case import IndexarDocumentosUseCase
from questao3.application.use_cases.buscar_documentos_use_case import BuscarDocumentosUseCase
from questao3.infrastructure.sentence_transformer_service import SentenceTransformerEmbeddingService
from questao3.infrastructure.faiss_vector_store import FAISSVectorStore


class BuscaSemanticaFactory:
    @staticmethod
    def criar_sistema(
        model_name: str = 'all-MiniLM-L6-v2'
    ) -> Tuple[IndexarDocumentosUseCase, BuscarDocumentosUseCase]:
        embedding_service = SentenceTransformerEmbeddingService(model_name)
        vector_store = FAISSVectorStore(embedding_service.dimensao)
        
        indexar_use_case = IndexarDocumentosUseCase(embedding_service, vector_store)
        buscar_use_case = BuscarDocumentosUseCase(embedding_service, vector_store)
        
        return indexar_use_case, buscar_use_case
