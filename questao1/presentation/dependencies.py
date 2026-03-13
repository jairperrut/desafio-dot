from functools import lru_cache
from questao1.infrastructure.database import DatabaseConfig
from questao1.infrastructure.persistence.livro_repository_impl import LivroRepositorySQLAlchemy
from questao1.application.use_cases.cadastrar_livro import CadastrarLivroUseCase
from questao1.application.use_cases.listar_livros import ListarLivrosUseCase
from questao1.application.use_cases.buscar_livros import BuscarLivrosUseCase
from questao1.application.use_cases.obter_livro import ObterLivroUseCase


class DependencyContainer:
    def __init__(self):
        self._db_config = DatabaseConfig()
    
    def get_session(self):
        return self._db_config.get_session()
    
    def get_livro_repository(self):
        session = self.get_session()
        return LivroRepositorySQLAlchemy(session)
    
    def get_cadastrar_livro_use_case(self) -> CadastrarLivroUseCase:
        repository = self.get_livro_repository()
        return CadastrarLivroUseCase(repository)
    
    def get_listar_livros_use_case(self) -> ListarLivrosUseCase:
        repository = self.get_livro_repository()
        return ListarLivrosUseCase(repository)
    
    def get_buscar_livros_use_case(self) -> BuscarLivrosUseCase:
        repository = self.get_livro_repository()
        return BuscarLivrosUseCase(repository)
    
    def get_obter_livro_use_case(self) -> ObterLivroUseCase:
        repository = self.get_livro_repository()
        return ObterLivroUseCase(repository)


@lru_cache()
def get_dependency_container() -> DependencyContainer:
    return DependencyContainer()
