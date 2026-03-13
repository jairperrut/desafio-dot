from datetime import date

from sqlalchemy import String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class LivroORM(Base):
    __tablename__ = "livros"
    
    # Primary key com autoincrement
    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    
    # Campos obrigatórios com índices
    titulo: Mapped[str] = mapped_column(String(200), index=True)
    autor: Mapped[str] = mapped_column(String(100), index=True)
    data_publicacao: Mapped[date] = mapped_column()
    resumo: Mapped[str] = mapped_column(Text)
    
    def __repr__(self) -> str:
        return f"<LivroORM(id={self.id}, titulo='{self.titulo}', autor='{self.autor}')>"
