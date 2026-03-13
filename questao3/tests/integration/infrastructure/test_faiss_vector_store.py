import pytest
import numpy as np
from pathlib import Path

from questao3.infrastructure.faiss_vector_store import FAISSVectorStore
from questao3.domain.entities.documento import Documento


class TestFAISSVectorStore:
    
    def test_criar_vector_store(self):
        vector_store = FAISSVectorStore(dimensao=384)
        
        assert vector_store.total_documentos == 0
    
    def test_adicionar_embeddings(self):
        vector_store = FAISSVectorStore(dimensao=384)
        
        documentos = [
            Documento(id="doc_001", conteudo="Documento 1"),
            Documento(id="doc_002", conteudo="Documento 2")
        ]
        
        embeddings = np.random.rand(2, 384).astype(np.float32)
        
        vector_store.adicionar_embeddings(embeddings, documentos)
        
        assert vector_store.total_documentos == 2
    
    def test_buscar_similares(self):
        vector_store = FAISSVectorStore(dimensao=384)
        
        documentos = [
            Documento(id=f"doc_{i:03d}", conteudo=f"Documento {i}")
            for i in range(5)
        ]
        embeddings = np.random.rand(5, 384).astype(np.float32)
        vector_store.adicionar_embeddings(embeddings, documentos)
        
        query_embedding = np.random.rand(384).astype(np.float32)
        resultados = vector_store.buscar_similares(query_embedding, k=3)
        
        assert len(resultados) <= 3
        assert all(isinstance(r, tuple) for r in resultados)
        assert all(len(r) == 2 for r in resultados)  
        
        if len(resultados) > 1:
            scores = [r[1] for r in resultados]
            assert scores == sorted(scores, reverse=True)
    
    def test_obter_documento(self):
        vector_store = FAISSVectorStore(dimensao=384)
        
        doc = Documento(id="doc_test", conteudo="Teste de recuperação")
        embedding = np.random.rand(1, 384).astype(np.float32)
        
        vector_store.adicionar_embeddings(embedding, [doc])
        
        doc_recuperado = vector_store.obter_documento(0)  
        
        assert doc_recuperado is not None
        assert doc_recuperado.id == "doc_test"
        assert doc_recuperado.conteudo == "Teste de recuperação"
    
    def test_salvar_e_carregar(self, tmp_path: Path):
        vector_store = FAISSVectorStore(dimensao=384)
        
        documentos = [
            Documento(id=f"doc_{i}", conteudo=f"Doc {i}")
            for i in range(3)
        ]
        embeddings = np.random.rand(3, 384).astype(np.float32)
        vector_store.adicionar_embeddings(embeddings, documentos)
        
        arquivo = tmp_path / "test_vector_store"
        vector_store.salvar(str(arquivo))
        
        novo_store = FAISSVectorStore(dimensao=384)
        novo_store.carregar(str(arquivo))
        
        assert novo_store.total_documentos == 3
        
        doc = novo_store.obter_documento(0)  
        assert doc is not None
        assert doc.id == "doc_0"
    
    def test_buscar_em_store_vazio_deve_falhar(self):
        vector_store = FAISSVectorStore(dimensao=384)
        
        query_embedding = np.random.rand(384).astype(np.float32)
        
        with pytest.raises(ValueError, match="Vector store está vazio"):
            vector_store.buscar_similares(query_embedding, k=5)
