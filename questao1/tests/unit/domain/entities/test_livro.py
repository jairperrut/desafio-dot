import pytest
from datetime import date, timedelta

from questao1.domain.entities.livro import Livro
from questao1.domain.exceptions import DomainValidationException


class TestLivroEntity:
    
    def test_criar_livro_valido(self, livro_valido):
        livro = Livro(**livro_valido)
        
        assert livro.titulo == livro_valido["titulo"]
        assert livro.autor == livro_valido["autor"]
        assert livro.data_publicacao == livro_valido["data_publicacao"]
        assert livro.resumo == livro_valido["resumo"]
    
    def test_livro_titulo_vazio_deve_falhar(self, livro_valido):
        livro_valido["titulo"] = ""
        
        with pytest.raises(DomainValidationException) as exc_info:
            Livro(**livro_valido)
        assert exc_info.value.has_field_error("titulo")
    
    def test_livro_titulo_muito_longo_deve_falhar(self, livro_valido):
        livro_valido["titulo"] = "A" * 201
        
        with pytest.raises(DomainValidationException) as exc_info:
            Livro(**livro_valido)
        assert exc_info.value.has_field_error("titulo")
    
    def test_livro_autor_vazio_deve_falhar(self, livro_valido):
        livro_valido["autor"] = ""
        
        with pytest.raises(DomainValidationException) as exc_info:
            Livro(**livro_valido)
        assert exc_info.value.has_field_error("autor")
    
    def test_livro_autor_muito_longo_deve_falhar(self, livro_valido):
        livro_valido["autor"] = "A" * 101  # Limite é 100 caracteres
        
        with pytest.raises(DomainValidationException) as exc_info:
            Livro(**livro_valido)
        assert exc_info.value.has_field_error("autor")
        assert "100 caracteres" in str(exc_info.value.errors[0].message)
    
    def test_livro_data_futura_deve_falhar(self, livro_valido):
        livro_valido["data_publicacao"] = date.today() + timedelta(days=1)
        
        with pytest.raises(DomainValidationException) as exc_info:
            Livro(**livro_valido)
        assert exc_info.value.has_field_error("data_publicacao")
    
    def test_livro_resumo_muito_curto_deve_falhar(self, livro_valido):
        livro_valido["resumo"] = "Curto"
        
        with pytest.raises(DomainValidationException) as exc_info:
            Livro(**livro_valido)
        assert exc_info.value.has_field_error("resumo")
    
    def test_multiplos_erros_de_validacao(self, livro_valido):
        livro_valido["titulo"] = ""
        livro_valido["autor"] = ""
        livro_valido["resumo"] = "x"
        livro_valido["data_publicacao"] = date.today() + timedelta(days=1)
        
        with pytest.raises(DomainValidationException) as exc_info:
            Livro(**livro_valido)
        
        assert len(exc_info.value.errors) == 4
        assert exc_info.value.has_field_error("titulo")
        assert exc_info.value.has_field_error("autor")
        assert exc_info.value.has_field_error("resumo")
        assert exc_info.value.has_field_error("data_publicacao")
        
        errors_dict = exc_info.value.to_dict()
        assert "titulo" in errors_dict
        assert "autor" in errors_dict
        assert "resumo" in errors_dict
        assert "data_publicacao" in errors_dict
