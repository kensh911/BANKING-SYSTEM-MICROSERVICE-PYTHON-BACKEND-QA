import random

class FakeBankAPIClient:
    def get_rate(self, currency_from: str, currency_to: str) -> float:
        # Имитируем получение курса: генерируем случайное число от 50 до 100
        # Для пары USD -> RUB
        base_rate = 90.0
        fluctuation = random.uniform(-2.0, 2.0)
        return round(base_rate + fluctuation, 2)