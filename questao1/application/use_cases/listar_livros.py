from typing import List
from questao1.domain.entities.livro import Livro
from questao1.domain.repositories.livro_repository import ILivroRepository
from questao1.application.dtos.livro_dto import LivroDTO, ListarLivrosDTO


class ListarLivrosUseCase:
    def __init__(self, livro_repository: ILivroRepository):
        self._livro_repository = livro_repository
    
    def executar(self, parametros: ListarLivrosDTO) -> List[LivroDTO]:
        livros = self._livro_repository.listar_todos(parametros.skip, parametros.limit)
        return [self._to_dto(livro) for livro in livros]
    
    @staticmethod
    def _to_dto(livro: Livro) -> LivroDTO:
        return LivroDTO(
            id=livro.id,
            titulo=livro.titulo,
            autor=livro.autor,
            data_publicacao=livro.data_publicacao,
            resumo=livro.resumo
        )
