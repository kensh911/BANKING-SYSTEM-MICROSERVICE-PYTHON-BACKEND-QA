from domain.models import ExchangeRate
from infrastructure.database import SessionLocal, DBExchangeRate

class SQLiteRepository:
    def save(self, rate: ExchangeRate):
        db = SessionLocal()
        try:
            # Превращаем доменную модель в модель базы данных и сохраняем
            db_rate = DBExchangeRate(
                currency_from=rate.currency_from,
                currency_to=rate.currency_to,
                rate=rate.rate,
                created_at=rate.created_at
            )
            db.add(db_rate)
            db.commit()
        finally:
            db.close()