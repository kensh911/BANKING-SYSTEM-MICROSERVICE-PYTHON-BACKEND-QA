from pydantic import BaseModel
from datetime import datetime

# Это наша доменная модель. Простая структура данных.
class ExchangeRate(BaseModel):
    currency_from: str
    currency_to: str
    rate: float
    created_at: datetime = datetime.now()