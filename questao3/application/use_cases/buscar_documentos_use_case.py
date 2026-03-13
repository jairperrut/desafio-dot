

from typing import List
from questao3.domain.entities.resultado_busca import ResultadoBusca
from questao3.domain.repositories.i_embedding_service import IEmbeddingService
from questao3.domain.repositories.i_vector_store import IVectorStore
from questao3.application.dtos.buscar_documentos_dto import BuscarDocumentosDTO


class BuscarDocumentosUseCase:
    
    def __init__(
        self,
        embedding_service: IEmbeddingService,
        vector_store: IVectorStore
    ):
        self._embedding_service = embedding_service
        self._vector_store = vector_store
    
    def executar(self, dto: BuscarDocumentosDTO) -> List[ResultadoBusca]:
        if not dto.query or len(dto.query.strip()) == 0:
            raise ValueError("Query não pode ser vazia")
        
        print(f"🔍 Gerando embedding da query...")
        query_embedding = self._embedding_service.gerar_embedding(dto.query)
        
        print(f"🔎 Buscando {dto.quantidade_resultados} documentos mais similares...")
        resultados_indices = self._vector_store.buscar_similares(
            query_embedding,
            k=dto.quantidade_resultados
        )
        
        # Construir resultados
        resultados = []
        for ranking, (indice, score) in enumerate(resultados_indices, 1):
            documento = self._vector_store.obter_documento(indice)
            resultado = ResultadoBusca(
                documento=documento,
                score=float(score),
                ranking=ranking
            )
            resultados.append(resultado)
        
        return resultados
