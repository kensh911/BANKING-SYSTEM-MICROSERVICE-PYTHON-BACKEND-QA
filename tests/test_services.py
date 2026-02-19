from application.services import CurrencyService
from domain.models import ExchangeRate

# Фейковый API-клиент для тестов
class MockBankAPI:
    def get_rate(self, currency_from: str, currency_to: str) -> float:
        return 75.5 # Всегда возвращаем одно число для предсказуемости теста

# Фейковый репозиторий для тестов
class MockRepository:
    def __init__(self):
        self.saved_data = []

    def save(self, rate: ExchangeRate):
        self.saved_data.append(rate)

def test_fetch_and_save_rate():
    # Подготовка (Arrange)
    mock_repo = MockRepository()
    mock_api = MockBankAPI()
    service = CurrencyService(repository=mock_repo, bank_api_client=mock_api)

    # Действие (Act)
    result = service.fetch_and_save_rate("USD", "RUB")

    # Проверка (Assert)
    assert result.currency_from == "USD"
    assert result.currency_to == "RUB"
    assert result.rate == 75.5
    # Проверяем, что репозиторий действительно сохранил данные
    assert len(mock_repo.saved_data) == 1
    assert mock_repo.saved_data[0].rate == 75.5