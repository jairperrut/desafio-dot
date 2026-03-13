from questao1.domain.entities.livro import Livro
from questao1.domain.repositories.livro_repository import ILivroRepository
from questao1.application.dtos.livro_dto import CadastrarLivroDTO, LivroDTO


class CadastrarLivroUseCase:
    def __init__(self, livro_repository: ILivroRepository):
        self._livro_repository = livro_repository
    
    def executar(self, dados: CadastrarLivroDTO) -> LivroDTO:
        livro = Livro(
            titulo=dados.titulo,
            autor=dados.autor,
            data_publicacao=dados.data_publicacao,
            resumo=dados.resumo
        )
        
        livro_salvo = self._livro_repository.salvar(livro)
        
        return self._to_dto(livro_salvo)
    
    @staticmethod
    def _to_dto(livro: Livro) -> LivroDTO:
        return LivroDTO(
            id=livro.id,
            titulo=livro.titulo,
            autor=livro.autor,
            data_publicacao=livro.data_publicacao,
            resumo=livro.resumo
        )
