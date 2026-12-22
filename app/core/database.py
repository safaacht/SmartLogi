from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.core.config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False,autocommit=False)

class Base(DeclarativeBase) :
    """Classe mère de tous les modèles SQLAlchemy."""


def get_db() :
    db = SessionLocal()

    try:
        yield db
    finally :
        db.close()    
