from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

# Создаем файл базы данных test_bank.db
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_bank.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Описание таблицы в базе данных (ORM модель)
class DBExchangeRate(Base):
    __tablename__ = "exchange_rates"

    id = Column(Integer, primary_key=True, index=True)
    currency_from = Column(String, index=True)
    currency_to = Column(String, index=True)
    rate = Column(Float)
    created_at = Column(DateTime, default=datetime.now)

# Создаем таблицы
Base.metadata.create_all(bind=engine)