import pytest
import numpy as np

@pytest.mark.slow
class TestSentenceTransformerEmbeddingService:
    
    def test_gerar_embedding_single(self, embedding_service_real):
        embedding = embedding_service_real.gerar_embedding("Python é uma linguagem")
        
        assert isinstance(embedding, np.ndarray)
        assert embedding.shape[0] == 384
        assert embedding.dtype == np.float32
    
    def test_gerar_embeddings_batch(self, embedding_service_real):
        textos = [
            "Python é uma linguagem",
            "JavaScript para web",
            "Machine learning com Python"
        ]
        
        embeddings = embedding_service_real.gerar_embeddings_batch(textos)
        
        assert isinstance(embeddings, np.ndarray)
        assert embeddings.shape == (3, 384)
        assert embeddings.dtype == np.float32
    
    def test_embeddings_similares_sao_proximos(self, embedding_service_real):
        texto1 = "Python é uma linguagem de programação"
        texto2 = "Python para programar"
        texto3 = "Receita de bolo de chocolate"
        
        emb1 = embedding_service_real.gerar_embedding(texto1)
        emb2 = embedding_service_real.gerar_embedding(texto2)
        emb3 = embedding_service_real.gerar_embedding(texto3)
        
        def similaridade_cosseno(a, b):
            return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
        
        sim_python = similaridade_cosseno(emb1, emb2)
        sim_diferente = similaridade_cosseno(emb1, emb3)
        
        assert sim_python > sim_diferente
        assert sim_python > 0.5
