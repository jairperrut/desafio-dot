import pytest

from questao1.application.use_cases.cadastrar_livro import CadastrarLivroUseCase
from questao1.application.use_cases.obter_livro import ObterLivroUseCase
from questao1.application.dtos.livro_dto import CadastrarLivroDTO


class TestObterLivroUseCase:
    
    def test_obter_livro_existente(self, livro_repository, livro_valido):
        cadastrar_use_case = CadastrarLivroUseCase(livro_repository)
        cadastrado = cadastrar_use_case.executar(CadastrarLivroDTO(**livro_valido))
        
        obter_use_case = ObterLivroUseCase(livro_repository)
        resultado = obter_use_case.executar(cadastrado.id)
        
        assert resultado.id == cadastrado.id
        assert resultado.titulo == livro_valido["titulo"]
    
    def test_obter_livro_inexistente_deve_falhar(self, livro_repository):
        obter_use_case = ObterLivroUseCase(livro_repository)
        
        with pytest.raises(ValueError, match="não encontrado"):
            obter_use_case.executar(9999)
