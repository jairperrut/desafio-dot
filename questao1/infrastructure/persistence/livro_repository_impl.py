from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.orm import Session
from questao1.domain.entities.livro import Livro
from questao1.domain.repositories.livro_repository import ILivroRepository
from questao1.application.dtos.livro_dto import BuscarLivrosDTO
from questao1.infrastructure.orm.livro_orm import LivroORM


class LivroRepositorySQLAlchemy(ILivroRepository):
    def __init__(self, session: Session):
        self._session = session
    
    def salvar(self, livro: Livro) -> Livro:
        livro_orm = self._to_orm(livro)
        self._session.add(livro_orm)
        self._session.commit()
        self._session.refresh(livro_orm)
        return self._to_entity(livro_orm)
    
    def buscar_por_id(self, livro_id: int) -> Optional[Livro]:
        stmt = select(LivroORM).where(LivroORM.id == livro_id)
        livro_orm = self._session.execute(stmt).scalar_one_or_none()
        
        if not livro_orm:
            return None
        
        return self._to_entity(livro_orm)
    
    def listar_todos(self, skip: int = 0, limit: int = 100) -> List[Livro]:
        stmt = select(LivroORM).offset(skip).limit(limit)
        livros_orm = self._session.execute(stmt).scalars().all()
        return [self._to_entity(livro_orm) for livro_orm in livros_orm]
    
    def buscar(self, parametros: BuscarLivrosDTO) -> List[Livro]:
        stmt = select(LivroORM)
        
        if parametros.titulo:
            stmt = stmt.where(LivroORM.titulo.ilike(f"%{parametros.titulo}%"))
        
        if parametros.autor:
            stmt = stmt.where(LivroORM.autor.ilike(f"%{parametros.autor}%"))
        
        livros_orm = self._session.execute(stmt).scalars().all()
        return [self._to_entity(livro_orm) for livro_orm in livros_orm]
    
    @staticmethod
    def _to_orm(livro: Livro) -> LivroORM:
        return LivroORM(
            id=livro.id,
            titulo=livro.titulo,
            autor=livro.autor,
            data_publicacao=livro.data_publicacao,
            resumo=livro.resumo
        )
    
    @staticmethod
    def _to_entity(livro_orm: LivroORM) -> Livro:
        return Livro(
            id=livro_orm.id,
            titulo=livro_orm.titulo,
            autor=livro_orm.autor,
            data_publicacao=livro_orm.data_publicacao,
            resumo=livro_orm.resumo
        )
