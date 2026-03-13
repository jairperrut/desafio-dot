import pytest
from datetime import date
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from questao1.main import app
from questao1.infrastructure.orm.livro_orm import Base
from questao1.infrastructure.persistence.livro_repository_impl import LivroRepositorySQLAlchemy


@pytest.fixture
def test_db():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    yield session
    session.close()


@pytest.fixture
def livro_repository(test_db):
    return LivroRepositorySQLAlchemy(test_db)

@pytest.fixture
def livro_valido():

    return {
        "titulo": "Clean Architecture",
        "autor": "Robert C. Martin",
        "data_publicacao": date(2017, 9, 20),
        "resumo": "Um guia abrangente sobre arquitetura de software limpa e sustentável."
    }

@pytest.fixture
def client():
    return TestClient(app)
