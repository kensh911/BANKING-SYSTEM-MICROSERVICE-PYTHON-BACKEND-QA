from domain.models import ExchangeRate

class CurrencyService:
    # Принцип внедрения зависимостей (Dependency Injection) из SOLID.
    # Мы передаем репозиторий и API клиента снаружи.
    def __init__(self, repository, bank_api_client):
        self.repository = repository
        self.bank_api_client = bank_api_client

    def fetch_and_save_rate(self, currency_from: str, currency_to: str) -> ExchangeRate:
        # 1. Получаем курс из "банка"
        rate_value = self.bank_api_client.get_rate(currency_from, currency_to)
        
        # 2. Создаем доменную модель
        rate_model = ExchangeRate(
            currency_from=currency_from, 
            currency_to=currency_to, 
            rate=rate_value
        )
        
        # 3. Сохраняем в базу данных
        self.repository.save(rate_model)
        
        return rate_model