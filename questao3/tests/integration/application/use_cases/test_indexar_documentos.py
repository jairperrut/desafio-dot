import pytest

from questao3.application.dtos.indexar_documentos_dto import IndexarDocumentosDTO
from questao3.application.use_cases.indexar_documentos_use_case import IndexarDocumentosUseCase
from questao3.domain.entities.documento import Documento


class TestIndexarDocumentosUseCase:
    
    def test_indexar_documentos_sucesso(self, mock_embedding_service, vector_store, documentos_exemplo):
        use_case = IndexarDocumentosUseCase(mock_embedding_service, vector_store)
        
        dto = IndexarDocumentosDTO(documentos=documentos_exemplo)
        resultado = use_case.executar(dto)
        
        assert resultado["total_documentos"] == 3
        assert resultado["dimensao_embeddings"] == mock_embedding_service.dimensao
        assert len(resultado["documentos_indexados"]) == 3
        assert all(doc_id.startswith("doc_") for doc_id in resultado["documentos_indexados"])
    
    def test_indexar_lista_vazia_deve_falhar(self, mock_embedding_service, vector_store):
        use_case = IndexarDocumentosUseCase(mock_embedding_service, vector_store)
        
        dto = IndexarDocumentosDTO(documentos=[])
        
        with pytest.raises(ValueError, match="não pode estar vazia"):
            use_case.executar(dto)
    
    def test_indexar_documentos_verifica_embeddings_gerados(self, mock_embedding_service, vector_store):
        use_case = IndexarDocumentosUseCase(mock_embedding_service, vector_store)
        
        documentos = [
            Documento(id="doc_a", conteudo="Documento A"),
            Documento(id="doc_b", conteudo="Documento B"),
        ]
        
        dto = IndexarDocumentosDTO(documentos=documentos)
        resultado = use_case.executar(dto)
        
        # Verificar que vector store tem os documentos
        assert vector_store.total_documentos == 2
        
        # Verificar que pode recuperar documentos por índice
        doc_recuperado = vector_store.obter_documento(0)  # Primeiro documento
        assert doc_recuperado is not None
        assert doc_recuperado.id == "doc_a"
