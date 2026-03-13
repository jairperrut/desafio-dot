

from typing import List
from questao3.domain.entities.resultado_busca import ResultadoBusca
from questao3.application.use_cases.indexar_documentos_use_case import IndexarDocumentosUseCase
from questao3.application.use_cases.buscar_documentos_use_case import BuscarDocumentosUseCase


class BuscaSemanticaCLI:
    
    def __init__(
        self,
        indexar_use_case: IndexarDocumentosUseCase,
        buscar_use_case: BuscarDocumentosUseCase
    ):
        self._indexar_use_case = indexar_use_case
        self._buscar_use_case = buscar_use_case
    
    def exibir_cabecalho(self):
        print("=" * 80)
        print("QUESTÃO 3: SISTEMA DE BUSCA SEMÂNTICA")
        print("=" * 80)
        print("\n🔍 Busca Semântica com Embeddings + FAISS Vector Store")
        print("\n📚 Tecnologias:")
        print("  - Sentence Transformers para embeddings")
        print("  - FAISS para vector store")
        print("  - Busca por similaridade semântica")
        print("\n" + "=" * 80 + "\n")
    
    def exibir_resultados(self, resultados: List[ResultadoBusca]):
        print(f"\n{'=' * 80}")
        print(f"RESULTADOS DA BUSCA ({len(resultados)} documentos encontrados)")
        print('=' * 80 + "\n")
        
        for resultado in resultados:
            print(f"🏆 Ranking #{resultado.ranking}")
            print(f"📄 Documento: {resultado.documento.id}")
            print(f"📊 Score de Similaridade: {resultado.score:.4f}")
            print(f"📝 Conteúdo:")
            print(f"   {resultado.documento.conteudo[:200]}...")
            if resultado.documento.metadados:
                print(f"ℹ️  Metadados: {resultado.documento.metadados}")
            print("-" * 80 + "\n")
