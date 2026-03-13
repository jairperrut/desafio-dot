import pytest

from questao3.domain.entities.documento import Documento
from questao3.domain.entities.resultado_busca import ResultadoBusca


class TestResultadoBusca:
    
    def test_criar_resultado_busca_valido(self):
        doc = Documento(id="doc_001", conteudo="Teste")
        resultado = ResultadoBusca(documento=doc, score=0.95, ranking=1)
        
        assert resultado.documento == doc
        assert resultado.score == 0.95
        assert resultado.ranking == 1
    
    def test_str_resultado_busca(self):
        doc = Documento(id="doc_001", conteudo="Teste de representação")
        resultado = ResultadoBusca(documento=doc, score=0.95, ranking=1)
        
        str_repr = str(resultado)
        assert "doc_001" in str_repr
        assert "0.95" in str_repr
    
    def test_resultado_com_score_zero(self):
        doc = Documento(id="doc_002", conteudo="Score baixo")
        resultado = ResultadoBusca(documento=doc, score=0.0, ranking=5)
        
        assert resultado.score == 0.0
        assert resultado.ranking == 5
    
    def test_resultado_com_score_maximo(self):
        doc = Documento(id="doc_003", conteudo="Match perfeito")
        resultado = ResultadoBusca(documento=doc, score=1.0, ranking=1)
        
        assert resultado.score == 1.0
        assert resultado.ranking == 1
