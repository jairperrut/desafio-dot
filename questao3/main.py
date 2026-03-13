

from questao3.presentation.busca_semantica_factory import BuscaSemanticaFactory
from questao3.presentation.busca_semantica_cli import BuscaSemanticaCLI
from questao3.presentation.documentos_exemplo import DocumentosExemplo
from questao3.application.dtos.indexar_documentos_dto import IndexarDocumentosDTO
from questao3.application.dtos.buscar_documentos_dto import BuscarDocumentosDTO


def main():
    print("🚀 Inicializando Sistema de Busca Semântica...\n")
    indexar_use_case, buscar_use_case = BuscaSemanticaFactory.criar_sistema()
    
    # Criar CLI
    cli = BuscaSemanticaCLI(indexar_use_case, buscar_use_case)
    cli.exibir_cabecalho()
    
    # Indexar documentos de exemplo
    print("📚 ETAPA 1: INDEXAÇÃO DE DOCUMENTOS")
    print("=" * 80 + "\n")
    
    documentos = DocumentosExemplo.obter_documentos()
    print(f"📄 Total de documentos a indexar: {len(documentos)}\n")
    
    dto_indexar = IndexarDocumentosDTO(documentos=documentos)
    resultado_indexacao = indexar_use_case.executar(dto_indexar)
    
    print(f"\n✅ Indexação concluída!")
    print(f"   - Documentos indexados: {resultado_indexacao['total_documentos']}")
    print(f"   - Dimensão dos embeddings: {resultado_indexacao['dimensao_embeddings']}")
    
    # Exemplos de buscas
    print(f"\n\n🔍 ETAPA 2: BUSCAS SEMÂNTICAS")
    print("=" * 80 + "\n")
    
    queries_exemplo = [
        "Como funciona inteligência artificial e machine learning?",
        "Desenvolvimento web com JavaScript",
        "Containerização e implantação de aplicações"
    ]
    
    for i, query in enumerate(queries_exemplo, 1):
        print(f"\n{'#' * 80}")
        print(f"BUSCA #{i}")
        print('#' * 80)
        print(f"\n🔎 Query: \"{query}\"")
        
        dto_buscar = BuscarDocumentosDTO(query=query, quantidade_resultados=3)
        resultados = buscar_use_case.executar(dto_buscar)
        
        cli.exibir_resultados(resultados)
    
    print("\n" + "=" * 80)
    print("✅ DEMONSTRAÇÃO CONCLUÍDA")
    print("=" * 80)


if __name__ == "__main__":
    main()
