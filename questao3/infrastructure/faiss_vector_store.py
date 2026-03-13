

from typing import List, Tuple
import numpy as np
import faiss
import pickle

from questao3.domain.entities.documento import Documento
from questao3.domain.repositories.i_vector_store import IVectorStore


class FAISSVectorStore(IVectorStore):
    
    def __init__(self, dimensao: int):
        self._dimensao = dimensao
        self._index = faiss.IndexFlatL2(dimensao)
        self._documentos: List[Documento] = []
        print(f"✅ Vector store FAISS criado (dimensão: {dimensao})")
    
    def adicionar_embeddings(self, embeddings: np.ndarray, documentos: List[Documento]) -> None:
        if embeddings.shape[0] != len(documentos):
            raise ValueError("Número de embeddings e documentos deve ser igual")
        
        faiss.normalize_L2(embeddings)
        self._index.add(embeddings)
        self._documentos.extend(documentos)
        
        print(f"✅ {len(documentos)} documentos adicionados ao vector store")
        print(f"   Total de documentos: {len(self._documentos)}")
    
    def buscar_similares(self, query_embedding: np.ndarray, k: int = 5) -> List[Tuple[int, float]]:
        if len(self._documentos) == 0:
            raise ValueError("Vector store está vazio. Indexe documentos primeiro.")
        
        k = min(k, len(self._documentos))
        
        query_embedding = query_embedding.reshape(1, -1)
        faiss.normalize_L2(query_embedding)
        
        distances, indices = self._index.search(query_embedding, k)
        
        resultados = []
        for idx, dist in zip(indices[0], distances[0]):
            similarity = 1 / (1 + dist)
            resultados.append((int(idx), float(similarity)))
        
        return resultados
    
    def obter_documento(self, indice: int) -> Documento:
        return self._documentos[indice]
    
    def salvar(self, caminho_base: str) -> None:
        faiss.write_index(self._index, f"{caminho_base}.index")
        
        with open(f"{caminho_base}.docs", 'wb') as f:
            pickle.dump(self._documentos, f)
        
        print(f"✅ Vector store salvo em: {caminho_base}.*")
    
    def carregar(self, caminho_base: str) -> None:
        self._index = faiss.read_index(f"{caminho_base}.index")
        
        with open(f"{caminho_base}.docs", 'rb') as f:
            self._documentos = pickle.load(f)
        
        print(f"✅ Vector store carregado de: {caminho_base}.*")
        print(f"   Total de documentos: {len(self._documentos)}")
    
    @property
    def total_documentos(self) -> int:
        return len(self._documentos)
