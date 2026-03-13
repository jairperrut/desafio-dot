from dataclasses import dataclass
from typing import List
from questao3.domain.entities.documento import Documento


@dataclass
class IndexarDocumentosDTO:
    documentos: List[Documento]
