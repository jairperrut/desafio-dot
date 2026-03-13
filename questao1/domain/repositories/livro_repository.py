from abc import ABC, abstractmethod
from typing import List, Optional
from questao1.domain.entities.livro import Livro
from questao1.application.dtos.livro_dto import BuscarLivrosDTO


class ILivroRepository(ABC):
    @abstractmethod
    def salvar(self, livro: Livro) -> Livro:
        pass
    
    @abstractmethod
    def buscar_por_id(self, livro_id: int) -> Optional[Livro]:
        pass
    
    @abstractmethod
    def listar_todos(self, skip: int = 0, limit: int = 100) -> List[Livro]:
        pass
    
    @abstractmethod
    def buscar(self, parametros: BuscarLivrosDTO) -> List[Livro]:
        pass
