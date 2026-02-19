from fastapi import APIRouter
from application.services import CurrencyService
from infrastructure.repositories import SQLiteRepository
from infrastructure.bank_api import FakeBankAPIClient

router = APIRouter()

# Собираем наши "детали" вместе (Dependency Injection)
repository = SQLiteRepository()
bank_api = FakeBankAPIClient()
service = CurrencyService(repository=repository, bank_api_client=bank_api)

@router.post("/rates/{currency_from}/{currency_to}")
def fetch_and_save_exchange_rate(currency_from: str, currency_to: str):
    # Вызываем сервис, который сделает всю бизнес-логику
    rate = service.fetch_and_save_rate(currency_from, currency_to)
    return {"message": "Успешно сохранено", "data": rate}