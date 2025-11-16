from typing import Generator
from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session

from db.utils import get_settings

settings = get_settings()

SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.db_user}:{settings.db_pass}@127.0.0.1:5432/{settings.db_name}"

# Синхронный engine вместо AsyncEngine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    # echo="debug",
    echo=True,
)

# Синхронная sessionmaker вместо async
SessionLocal = sessionmaker(
    bind=engine,
    class_=Session,  # Обычная Session вместо AsyncSession
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)

Base = declarative_base()


def get_session() -> Generator[Session, None, None]:
    # Синхронный контекстный менеджер
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_context_session() -> Generator[Session, None, None]:
    # Синхронный контекстный менеджер
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_models():
    # Синхронные операции
    Base.metadata.create_all(bind=engine)
