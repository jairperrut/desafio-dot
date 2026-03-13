from dataclasses import dataclass
from datetime import date
from typing import Optional, List

from questao1.domain.exceptions import DomainValidationException, ValidationError


@dataclass
class CadastrarLivroDTO:
    titulo: str
    autor: str
    data_publicacao: date
    resumo: str


@dataclass
class LivroDTO:
    id: int
    titulo: str
    autor: str
    data_publicacao: date
    resumo: str


@dataclass
class BuscarLivrosDTO:
    titulo: Optional[str] = None
    autor: Optional[str] = None
    
    def __post_init__(self):
        errors: List[ValidationError] = []
        
        if not self.titulo and not self.autor:
            errors.append(
                ValidationError(
                    field="busca",
                    message="Forneça pelo menos um parâmetro de busca: titulo ou autor"
                )
            )
        
        if errors:
            raise DomainValidationException(errors)


@dataclass
class ListarLivrosDTO:
    skip: int = 0
    limit: int = 100
    
    def __post_init__(self):
        errors: List[ValidationError] = []
        
        if self.skip < 0:
            errors.append(
                ValidationError(
                    field="skip",
                    message="skip não pode ser negativo"
                )
            )
        
        if self.limit < 1:
            errors.append(
                ValidationError(
                    field="limit",
                    message="limit deve ser pelo menos 1"
                )
            )
        
        if self.limit > 1000:
            errors.append(
                ValidationError(
                    field="limit",
                    message="limit não pode exceder 1000"
                )
            )
        
        if errors:
            raise DomainValidationException(errors)
