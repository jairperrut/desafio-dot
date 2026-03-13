import pytest

from questao1.application.use_cases.cadastrar_livro import CadastrarLivroUseCase
from questao1.application.use_cases.listar_livros import ListarLivrosUseCase
from questao1.application.dtos.livro_dto import CadastrarLivroDTO, ListarLivrosDTO


class TestListarLivrosUseCase:
    
    def test_listar_livros_vazio(self, livro_repository):
        use_case = ListarLivrosUseCase(livro_repository)
        dto = ListarLivrosDTO()
        
        resultados = use_case.executar(dto)
        
        assert len(resultados) == 0
    
    def test_listar_livros_com_dados(self, livro_repository, livro_valido):
        cadastrar_use_case = CadastrarLivroUseCase(livro_repository)
        cadastrar_use_case.executar(CadastrarLivroDTO(**livro_valido))
        
        livro_valido["titulo"] = "Domain-Driven Design"
        cadastrar_use_case.executar(CadastrarLivroDTO(**livro_valido))
        
        listar_use_case = ListarLivrosUseCase(livro_repository)
        dto = ListarLivrosDTO()
        resultados = listar_use_case.executar(dto)
        
        assert len(resultados) == 2
    
    def test_listar_com_paginacao_skip_negativo_deve_falhar(self, livro_repository):
        from questao1.domain.exceptions import DomainValidationException
        
        with pytest.raises(DomainValidationException) as exc_info:
            ListarLivrosDTO(skip=-1, limit=10)
        assert exc_info.value.has_field_error("skip")
    
    def test_listar_com_limit_acima_maximo_deve_falhar(self, livro_repository):
        from questao1.domain.exceptions import DomainValidationException
        
        with pytest.raises(DomainValidationException) as exc_info:
            ListarLivrosDTO(skip=0, limit=1001)
        assert exc_info.value.has_field_error("limit")
    
    def test_listar_com_limit_abaixo_minimo_deve_falhar(self, livro_repository):
        from questao1.domain.exceptions import DomainValidationException
        
        with pytest.raises(DomainValidationException) as exc_info:
            ListarLivrosDTO(skip=0, limit=0)
        assert exc_info.value.has_field_error("limit")
