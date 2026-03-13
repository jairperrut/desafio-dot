import pytest

from questao1.application.use_cases.cadastrar_livro import CadastrarLivroUseCase
from questao1.application.use_cases.buscar_livros import BuscarLivrosUseCase
from questao1.application.dtos.livro_dto import CadastrarLivroDTO, BuscarLivrosDTO
from questao1.domain.exceptions import DomainValidationException


class TestBuscarLivrosUseCase:
    
    def test_buscar_por_titulo(self, livro_repository, livro_valido):
        # Cadastrar livro
        cadastrar_use_case = CadastrarLivroUseCase(livro_repository)
        cadastrar_use_case.executar(CadastrarLivroDTO(**livro_valido))
        
        # Buscar
        buscar_use_case = BuscarLivrosUseCase(livro_repository)
        dto = BuscarLivrosDTO(titulo="Clean")
        resultados = buscar_use_case.executar(dto)
        
        assert len(resultados) == 1
        assert "Clean" in resultados[0].titulo
    
    def test_buscar_por_autor(self, livro_repository, livro_valido):
        cadastrar_use_case = CadastrarLivroUseCase(livro_repository)
        cadastrar_use_case.executar(CadastrarLivroDTO(**livro_valido))
        
        buscar_use_case = BuscarLivrosUseCase(livro_repository)
        dto = BuscarLivrosDTO(autor="Martin")
        resultados = buscar_use_case.executar(dto)
        
        assert len(resultados) == 1
        assert "Martin" in resultados[0].autor
    
    def test_buscar_sem_parametros_deve_falhar(self, livro_repository):
        with pytest.raises(DomainValidationException):
            BuscarLivrosDTO()
    
    def test_buscar_com_strings_vazias_deve_falhar(self, livro_repository):
        with pytest.raises(DomainValidationException) as exc_info:
            BuscarLivrosDTO(titulo="", autor="")
        
        assert "pelo menos um parâmetro" in str(exc_info.value.errors[0].message).lower()
    
    def test_buscar_com_titulo_vazio_e_autor_valido(self, livro_repository, livro_valido):
        cadastrar_use_case = CadastrarLivroUseCase(livro_repository)
        cadastrar_use_case.executar(CadastrarLivroDTO(**livro_valido))
        
        buscar_use_case = BuscarLivrosUseCase(livro_repository)
        dto = BuscarLivrosDTO(titulo=None, autor="Martin")
        resultados = buscar_use_case.executar(dto)
        
        assert len(resultados) == 1
        assert "Martin" in resultados[0].autor
