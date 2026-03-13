import pytest

from questao3.application.dtos.indexar_documentos_dto import IndexarDocumentosDTO
from questao3.application.dtos.buscar_documentos_dto import BuscarDocumentosDTO
from questao3.application.use_cases.indexar_documentos_use_case import IndexarDocumentosUseCase
from questao3.application.use_cases.buscar_documentos_use_case import BuscarDocumentosUseCase
from questao3.domain.entities.documento import Documento
from questao3.infrastructure.faiss_vector_store import FAISSVectorStore


class TestIntegracaoCompleta:
    
    def test_fluxo_completo_indexacao_e_busca(self, mock_embedding_service):
        vector_store = FAISSVectorStore(dimensao=mock_embedding_service.dimensao)
        
        documentos = [
            Documento(
                id="python_001",
                conteudo="Python é uma linguagem de programação de alto nível",
                metadados={"categoria": "programação", "linguagem": "python"}
            ),
            Documento(
                id="js_001",
                conteudo="JavaScript é usado para desenvolvimento web frontend",
                metadados={"categoria": "programação", "linguagem": "javascript"}
            ),
            Documento(
                id="ml_001",
                conteudo="Machine Learning usa algoritmos para análise de dados",
                metadados={"categoria": "ia", "subcategoria": "ml"}
            ),
            Documento(
                id="python_002",
                conteudo="Python tem bibliotecas excelentes para ciência de dados",
                metadados={"categoria": "programação", "linguagem": "python"}
            ),
        ]
        
        indexar_use_case = IndexarDocumentosUseCase(mock_embedding_service, vector_store)
        dto_indexar = IndexarDocumentosDTO(documentos=documentos)
        resultado_indexacao = indexar_use_case.executar(dto_indexar)
        
        assert resultado_indexacao["total_documentos"] == 4
        assert vector_store.total_documentos == 4
        
        buscar_use_case = BuscarDocumentosUseCase(mock_embedding_service, vector_store)
        
        dto_buscar = BuscarDocumentosDTO(
            query="linguagem Python programação",
            quantidade_resultados=2
        )
        resultados = buscar_use_case.executar(dto_buscar)
        
        assert len(resultados) <= 2
        assert all(r.documento is not None for r in resultados)
        assert all(r.score >= 0 for r in resultados)
        assert all(r.ranking > 0 for r in resultados)
        
        for i, resultado in enumerate(resultados, start=1):
            assert resultado.ranking == i
        
        dto_buscar2 = BuscarDocumentosDTO(
            query="web desenvolvimento",
            quantidade_resultados=1
        )
        resultados2 = buscar_use_case.executar(dto_buscar2)
        
        assert len(resultados2) == 1
        assert resultados2[0].ranking == 1
    
    def test_fluxo_com_documentos_vazios_apos_indexacao(self, mock_embedding_service):
        vector_store = FAISSVectorStore(dimensao=mock_embedding_service.dimensao)
        buscar_use_case = BuscarDocumentosUseCase(mock_embedding_service, vector_store)
        
        dto = BuscarDocumentosDTO(query="teste", quantidade_resultados=5)
        
        with pytest.raises(ValueError, match="Vector store está vazio"):
            buscar_use_case.executar(dto)
    
    def test_recuperacao_de_documento_especifico_apos_indexacao(self, mock_embedding_service):
        vector_store = FAISSVectorStore(dimensao=mock_embedding_service.dimensao)
        
        doc_especifico = Documento(
            id="doc_especial",
            conteudo="Este é um documento especial para teste",
            metadados={"tipo": "especial"}
        )
        
        indexar_use_case = IndexarDocumentosUseCase(mock_embedding_service, vector_store)
        dto = IndexarDocumentosDTO(documentos=[doc_especifico])
        indexar_use_case.executar(dto)
        
        doc_recuperado = vector_store.obter_documento(0)
        
        assert doc_recuperado is not None
        assert doc_recuperado.id == "doc_especial"
        assert doc_recuperado.conteudo == doc_especifico.conteudo
        assert doc_recuperado.metadados == doc_especifico.metadados
