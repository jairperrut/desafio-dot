import pytest

from questao3.application.dtos.indexar_documentos_dto import IndexarDocumentosDTO
from questao3.application.dtos.buscar_documentos_dto import BuscarDocumentosDTO
from questao3.application.use_cases.indexar_documentos_use_case import IndexarDocumentosUseCase
from questao3.application.use_cases.buscar_documentos_use_case import BuscarDocumentosUseCase
from questao3.domain.entities.resultado_busca import ResultadoBusca


class TestBuscarDocumentosUseCase:
    
    @pytest.fixture(autouse=True)
    def setup(self, mock_embedding_service, vector_store, documentos_exemplo):
        self.embedding_service = mock_embedding_service
        self.vector_store = vector_store
        
        # Indexar documentos antes de cada teste
        indexar_use_case = IndexarDocumentosUseCase(
            self.embedding_service,
            self.vector_store
        )
        dto_indexar = IndexarDocumentosDTO(documentos=documentos_exemplo)
        indexar_use_case.executar(dto_indexar)
    
    def test_buscar_documentos_sucesso(self):
        buscar_use_case = BuscarDocumentosUseCase(
            self.embedding_service,
            self.vector_store
        )
        
        dto = BuscarDocumentosDTO(query="programação Python", quantidade_resultados=2)
        resultados = buscar_use_case.executar(dto)
        
        assert len(resultados) <= 2
        assert all(isinstance(r, ResultadoBusca) for r in resultados)
        assert resultados[0].ranking == 1
        if len(resultados) > 1:
            assert resultados[1].ranking == 2
    
    def test_buscar_query_vazia_deve_falhar(self):
        buscar_use_case = BuscarDocumentosUseCase(
            self.embedding_service,
            self.vector_store
        )
        
        dto = BuscarDocumentosDTO(query="", quantidade_resultados=5)
        
        with pytest.raises(ValueError, match="Query não pode ser vazia"):
            buscar_use_case.executar(dto)
    
    def test_resultados_ordenados_por_relevancia(self):
        buscar_use_case = BuscarDocumentosUseCase(
            self.embedding_service,
            self.vector_store
        )
        
        dto = BuscarDocumentosDTO(query="Python", quantidade_resultados=3)
        resultados = buscar_use_case.executar(dto)
        
        # Verificar ordem de ranking (1, 2, 3...)
        for i, resultado in enumerate(resultados, start=1):
            assert resultado.ranking == i
        
        # Verificar que scores estão em ordem decrescente
        if len(resultados) > 1:
            for i in range(len(resultados) - 1):
                assert resultados[i].score >= resultados[i + 1].score
    
    def test_buscar_com_limite_de_resultados(self):
        buscar_use_case = BuscarDocumentosUseCase(
            self.embedding_service,
            self.vector_store
        )
        
        # Solicitar apenas 1 resultado
        dto = BuscarDocumentosDTO(query="Python web", quantidade_resultados=1)
        resultados = buscar_use_case.executar(dto)
        
        assert len(resultados) == 1
        assert resultados[0].ranking == 1
    
    def test_buscar_query_apenas_espacos_deve_falhar(self):
        buscar_use_case = BuscarDocumentosUseCase(
            self.embedding_service,
            self.vector_store
        )
        
        dto = BuscarDocumentosDTO(query="   ", quantidade_resultados=5)
        
        with pytest.raises(ValueError, match="Query não pode ser vazia"):
            buscar_use_case.executar(dto)
