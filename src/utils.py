import json
import os

import requests
from dotenv import load_dotenv

from logger_config import setup_logger

load_dotenv()
API_KEY = os.getenv("EXCHANGE_API_KEY")

# Настраиваем логгер
logger = setup_logger("utils")


def load_transactions(file_path):
    """Загружает транзакции из файла"""
    logger.info(f"Загрузка файла {file_path}")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            logger.info(f"Загружено {len(data)} транзакций")
            return data if isinstance(data, list) else []
    except:
        logger.error(f"Ошибка при загрузке {file_path}")
        return []


def get_exchange_rate(currency):
    """Получает курс валюты к рублю"""
    logger.info(f"Запрос курса {currency}")

    if not API_KEY:
        logger.error("Нет API ключа")
        return None

    try:
        response = requests.get(
            "https://api.apilayer.com/exchangerates_data/live",
            params={"base": "RUB", "symbols": currency},
            headers={"apikey": API_KEY},
        )
        data = response.json()

        if data.get("success"):
            rate = data["quotes"].get(f"RUB{currency}")
            logger.info(f"Курс {currency} = {rate}")
            return rate
        else:
            logger.error("Ошибка API")
            return None
    except:
        logger.error("Ошибка при запросе курса")
        return None


def convert_to_rubles(transaction):
    """Конвертирует транзакцию в рубли"""
    amount = transaction.get("amount", 0)
    currency = transaction.get("currency", "RUB")

    logger.info(f"Конвертация {amount} {currency}")

    if currency == "RUB":
        return amount

    rate = get_exchange_rate(currency)

    if rate is None:
        logger.warning(f"Не удалось конвертировать {currency}")
        return amount

    result = amount * rate
    logger.info(f"Результат: {result} RUB")
    return result
