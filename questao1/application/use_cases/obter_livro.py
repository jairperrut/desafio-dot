from questao1.domain.entities.livro import Livro
from questao1.domain.repositories.livro_repository import ILivroRepository
from questao1.application.dtos.livro_dto import LivroDTO


class ObterLivroUseCase:
    def __init__(self, livro_repository: ILivroRepository):
        self._livro_repository = livro_repository
    
    def executar(self, livro_id: int) -> LivroDTO:
        livro = self._livro_repository.buscar_por_id(livro_id)
        
        if not livro:
            raise ValueError(f"Livro com ID {livro_id} não encontrado")
        
        return self._to_dto(livro)
    
    @staticmethod
    def _to_dto(livro: Livro) -> LivroDTO:
        return LivroDTO(
            id=livro.id,
            titulo=livro.titulo,
            autor=livro.autor,
            data_publicacao=livro.data_publicacao,
            resumo=livro.resumo
        )
