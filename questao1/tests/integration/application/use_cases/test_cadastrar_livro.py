import pytest
from datetime import date

from questao1.application.use_cases.cadastrar_livro import CadastrarLivroUseCase
from questao1.application.dtos.livro_dto import CadastrarLivroDTO
from questao1.domain.exceptions import DomainValidationException


class TestCadastrarLivroUseCase:
    
    def test_cadastrar_livro_sucesso(self, livro_repository, livro_valido):
        use_case = CadastrarLivroUseCase(livro_repository)
        dto = CadastrarLivroDTO(**livro_valido)
        
        resultado = use_case.executar(dto)
        
        assert resultado.id is not None
        assert resultado.titulo == livro_valido["titulo"]
        assert resultado.autor == livro_valido["autor"]
    
    def test_cadastrar_livro_invalido_deve_falhar(self, livro_repository):
        use_case = CadastrarLivroUseCase(livro_repository)
        dto = CadastrarLivroDTO(
            titulo="",
            autor="Autor",
            data_publicacao=date.today(),
            resumo="Resumo válido com mais de 10 caracteres"
        )
        
        with pytest.raises(DomainValidationException):
            use_case.executar(dto)
