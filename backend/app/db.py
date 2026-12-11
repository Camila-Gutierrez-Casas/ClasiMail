from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import settings


class Base(DeclarativeBase):
    pass


# create_engine no conecta al crearse. Sin DATABASE_URL se usa una URL mínima
# para que el import no reviente; conectarse fallará con un error claro.
engine = create_engine(settings.DATABASE_URL or "postgresql+psycopg://", pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
