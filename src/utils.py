import json
import os
from dotenv import load_dotenv
import requests

# Загружаем секреты из .env файла
load_dotenv()

# Берем ключ из .env
API_KEY = os.getenv("EXCHANGE_API_KEY")


def load_transactions(file_path):
    """Загружает транзакции из файла"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data
    except:
        return []


def get_exchange_rate(currency):
    """Получает курс валюты к рублю"""
    if not API_KEY:
        print("Нет API ключа!")
        return None

    url = "https://api.apilayer.com/exchangerates_data/live"

    try:
        response = requests.get(
            url,
            params={"base": "RUB", "symbols": currency},
            headers={"apikey": API_KEY}
        )

        data = response.json()

        if data.get("success"):
            key = f"RUB{currency}"
            return data["quotes"].get(key)
        else:
            return None
    except:
        return None


def convert_to_rubles(transaction):
    """Конвертирует транзакцию в рубли"""
    amount = transaction.get("amount", 0)
    currency = transaction.get("currency", "RUB")

    # Если уже рубли - ничего не делаем
    if currency == "RUB":
        return amount

    rate = get_exchange_rate(currency)

    if rate is None:
        print(f"Не удалось конвертировать {currency}")
        return amount

    return amount * rate


if __name__ == "__main__":
    # Тест конвертации
    tx = {"amount": 100, "currency": "USD"}
    result = convert_to_rubles(tx)
    print(f"100 USD = {result} RUB")

    transactions = load_transactions("operations.json")
    print(f"Загружено транзакций: {len(transactions)}")