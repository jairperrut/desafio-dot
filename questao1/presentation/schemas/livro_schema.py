from pydantic import BaseModel, Field
from datetime import date


class LivroSchema(BaseModel):
    titulo: str = Field(
        ..., 
        min_length=1, 
        max_length=200,
        description="Título do livro",
        examples=["Clean Architecture"]
    )
    autor: str = Field(
        ..., 
        min_length=1, 
        max_length=100,
        description="Nome do autor",
        examples=["Robert C. Martin"]
    )
    data_publicacao: date = Field(
        ...,
        description="Data de publicação do livro",
        examples=["2017-09-20"]
    )
    resumo: str = Field(
        ..., 
        min_length=10,
        description="Resumo do livro",
        examples=["Um guia abrangente sobre arquitetura de software limpa e sustentável."]
    )


class LivroRespostaSchema(LivroSchema):
    id: int = Field(..., description="ID único do livro")
    
    class Config:
        from_attributes = True
