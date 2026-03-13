from typing import List, Dict
from dataclasses import dataclass


@dataclass
class ValidationError:
    field: str
    message: str
    
    def __str__(self) -> str:
        return f"{self.field}: {self.message}"


class DomainValidationException(Exception):
    def __init__(self, errors: List[ValidationError]):
        self.errors = errors
        super().__init__(self._format_message())
    
    def _format_message(self) -> str:
        if not self.errors:
            return "Erro de validação desconhecido"
        
        if len(self.errors) == 1:
            return str(self.errors[0].message)
        
        error_messages = [f"  - {error}" for error in self.errors]
        return "Foram encontrados os seguintes erros de validação:\n" + "\n".join(error_messages)
    
    def to_dict(self) -> Dict[str, List[str]]:
        result: Dict[str, List[str]] = {}
        for error in self.errors:
            if error.field not in result:
                result[error.field] = []
            result[error.field].append(error.message)
        return result
    
    def has_field_error(self, field: str) -> bool:
        return any(error.field == field for error in self.errors)
    
    def get_field_errors(self, field: str) -> List[str]:
        return [error.message for error in self.errors if error.field == field]


class EntityNotFoundException(Exception):
    """
    Exceção levantada quando uma entidade não é encontrada
    
    Exemplo: Buscar um livro por ID que não existe
    """
    pass
