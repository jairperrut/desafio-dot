from dataclasses import dataclass
from datetime import date
from typing import Optional, List

from questao1.domain.exceptions import DomainValidationException, ValidationError


@dataclass
class Livro:
    titulo: str
    autor: str
    data_publicacao: date
    resumo: str
    id: Optional[int] = None
    
    def __post_init__(self):
        errors: List[ValidationError] = []
        
        errors.extend(self._validar_titulo())
        errors.extend(self._validar_autor())
        errors.extend(self._validar_data_publicacao())
        errors.extend(self._validar_resumo())
        
        if errors:
            raise DomainValidationException(errors)
    
    def _validar_titulo(self) -> List[ValidationError]:
        errors = []
        
        if not self.titulo or len(self.titulo.strip()) == 0:
            errors.append(ValidationError(
                field="titulo",
                message="O título do livro não pode ser vazio"
            ))
        elif len(self.titulo) > 200:
            errors.append(ValidationError(
                field="titulo",
                message="O título do livro não pode exceder 200 caracteres"
            ))
        
        return errors
    
    def _validar_autor(self) -> List[ValidationError]:
        errors = []
        
        if not self.autor or len(self.autor.strip()) == 0:
            errors.append(ValidationError(
                field="autor",
                message="O autor do livro não pode ser vazio"
            ))
        elif len(self.autor) > 100:
            errors.append(ValidationError(
                field="autor",
                message="O nome do autor não pode exceder 100 caracteres"
            ))
        
        return errors
    
    def _validar_data_publicacao(self) -> List[ValidationError]:
        errors = []
        
        if not self.data_publicacao:
            errors.append(ValidationError(
                field="data_publicacao",
                message="A data de publicação é obrigatória"
            ))
        elif self.data_publicacao > date.today():
            errors.append(ValidationError(
                field="data_publicacao",
                message="A data de publicação não pode ser futura"
            ))
        
        return errors
    
    def _validar_resumo(self) -> List[ValidationError]:
        errors = []
        
        if not self.resumo or len(self.resumo.strip()) < 10:
            errors.append(ValidationError(
                field="resumo",
                message="O resumo deve ter pelo menos 10 caracteres"
            ))
        
        return errors
    
    def __str__(self) -> str:
        return f"Livro(id={self.id}, titulo='{self.titulo}', autor='{self.autor}')"
