

from typing import Dict
from questao3.domain.repositories.i_embedding_service import IEmbeddingService
from questao3.domain.repositories.i_vector_store import IVectorStore
from questao3.application.dtos.indexar_documentos_dto import IndexarDocumentosDTO


class IndexarDocumentosUseCase:
    
    def __init__(
        self,
        embedding_service: IEmbeddingService,
        vector_store: IVectorStore
    ):
        self._embedding_service = embedding_service
        self._vector_store = vector_store
    
    def executar(self, dto: IndexarDocumentosDTO) -> Dict[str, any]:
        documentos = dto.documentos
        
        if not documentos:
            raise ValueError("Lista de documentos não pode estar vazia")
        
        conteudos = [doc.conteudo for doc in documentos]
        
        print(f"📝 Gerando embeddings para {len(documentos)} documentos...")
        embeddings = self._embedding_service.gerar_embeddings_batch(conteudos)
        
        print(f"💾 Adicionando embeddings ao vector store...")
        self._vector_store.adicionar_embeddings(embeddings, documentos)
        
        return {
            "total_documentos": len(documentos),
            "dimensao_embeddings": embeddings.shape[1],
            "documentos_indexados": [doc.id for doc in documentos]
        }
