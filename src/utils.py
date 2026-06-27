import json
import os

import requests
from dotenv import load_dotenv

# Загружаем секреты из .env файла
load_dotenv()

# Берем ключ из .env
API_KEY = os.getenv("EXCHANGE_API_KEY")


def load_transactions(file_path):
    """Загружает транзакции из файла"""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except FileNotFoundError:
        return []  # Файл не найден
    except json.JSONDecodeError:
        return []  # Неправильный JSON
    except IOError:
        return []  # Ошибка чтения файла


def get_exchange_rate(currency):
    """Получает курс валюты к рублю"""
    if not API_KEY:
        print("Нет API ключа!")
        return None

    url = "https://api.apilayer.com/exchangerates_data/live"

    try:
        response = requests.get(url, params={"base": "RUB", "symbols": currency}, headers={"apikey": API_KEY})
        response.raise_for_status()

        data = response.json()

        if data.get("success"):
            key = f"RUB{currency}"
            return data["quotes"].get(key)
        else:
            return None

    except requests.exceptions.RequestException:
        return None  # Ошибка сети
    except (KeyError, ValueError):
        return None  # Ошибка в данных


def convert_to_rubles(transaction):
    """Конвертирует транзакцию в рубли"""
    amount = transaction.get("amount", 0)
    currency = transaction.get("currency", "RUB")

    # Если уже рубли - ничего не делаем
    if currency == "RUB":
        return amount

    # Получаем курс
    rate = get_exchange_rate(currency)

    # Если курс не получили - возвращаем как есть
    if rate is None:
        print(f"Не удалось конвертировать {currency}")
        return amount

    return amount * rate
