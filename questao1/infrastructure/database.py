from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from questao1.infrastructure.orm.livro_orm import Base


class DatabaseConfig:
    _instance = None
    _engine = None
    _session_factory = None
    
    def __new__(cls, database_url: str = "sqlite:////app/data/biblioteca.db"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._initialize(database_url)
        return cls._instance
    
    @classmethod
    def _initialize(cls, database_url: str):
        cls._engine = create_engine(
            database_url,
            connect_args={"check_same_thread": False} if "sqlite" in database_url else {}
        )
        cls._session_factory = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=cls._engine
        )
        
        Base.metadata.create_all(bind=cls._engine)
    
    @classmethod
    def get_session(cls) -> Session:
        if cls._session_factory is None:
            raise RuntimeError("DatabaseConfig não foi inicializado")
        return cls._session_factory()
    
    @classmethod
    def get_engine(cls):
        return cls._engine
