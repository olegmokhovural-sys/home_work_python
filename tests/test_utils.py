import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../src'))

import unittest
from unittest.mock import Mock, patch, mock_open
import json
from src.utils import load_transactions, get_exchange_rate, convert_to_rubles


class TestTransactions(unittest.TestCase):
    """Тесты для функций работы с транзакциями"""

    def setUp(self):  # <-- ВНУТРИ КЛАССА! 4 пробела отступ
        self.test_transactions = [
            {"amount": 100, "currency": "USD"},
            {"amount": 500, "currency": "EUR"},
            {"amount": 1000, "currency": "RUB"}
        ]

    def test_load_transactions_success(self):
        """Тест: успешная загрузка транзакций"""
        mock_data = json.dumps(self.test_transactions)

        with patch('builtins.open', mock_open(read_data=mock_data)):
            result = load_transactions("any_file.json")
            self.assertEqual(result, self.test_transactions)

    def test_load_transactions_empty_file(self):
        """Тест: пустой файл"""
        with patch('builtins.open', mock_open(read_data='')):
            result = load_transactions("empty.json")
            self.assertEqual(result, [])

    def test_load_transactions_not_list(self):
        """Тест: файл содержит не список"""
        mock_data = json.dumps({"error": "not list"})

        with patch('builtins.open', mock_open(read_data=mock_data)):
            result = load_transactions("not_list.json")
            self.assertEqual(result, [])

    def test_load_transactions_file_not_found(self):
        """Тест: файл не найден"""
        result = load_transactions("not_exist.json")
        self.assertEqual(result, [])


    @patch('utils.requests.get')
    def test_get_exchange_rate_api_error(self, mock_get):
        """Тест: ошибка API"""
        mock_response = Mock()
        mock_response.json.return_value = {
            "success": False,
            "error": {"info": "Invalid currency"}
        }
        mock_get.return_value = mock_response

        rate = get_exchange_rate("XYZ")
        self.assertIsNone(rate)

    @patch('utils.requests.get')
    def test_get_exchange_rate_network_error(self, mock_get):
        """Тест: ошибка сети"""
        mock_get.side_effect = Exception("Network error")

        rate = get_exchange_rate("USD")
        self.assertIsNone(rate)

    @patch('utils.requests.get')
    def test_get_exchange_rate_missing_key(self, mock_get):
        """Тест: ключ не найден в ответе"""
        mock_response = Mock()
        mock_response.json.return_value = {
            "success": True,
            "quotes": {}
        }
        mock_get.return_value = mock_response

        rate = get_exchange_rate("USD")
        self.assertIsNone(rate)

    @patch('utils.get_exchange_rate')
    def test_convert_to_rubles_usd(self, mock_get_rate):
        """Тест: конвертация USD в рубли"""
        mock_get_rate.return_value = 90.0

        transaction = {"amount": 100, "currency": "USD"}
        result = convert_to_rubles(transaction)

        self.assertEqual(result, 9000.0)
        mock_get_rate.assert_called_once_with("USD")

    @patch('utils.get_exchange_rate')
    def test_convert_to_rubles_rub(self, mock_get_rate):
        """Тест: RUB не конвертируется"""
        transaction = {"amount": 1000, "currency": "RUB"}
        result = convert_to_rubles(transaction)

        self.assertEqual(result, 1000.0)
        mock_get_rate.assert_not_called()

    @patch('utils.get_exchange_rate')
    def test_convert_to_rubles_unknown_currency(self, mock_get_rate):
        """Тест: неизвестная валюта"""
        mock_get_rate.return_value = None

        transaction = {"amount": 100, "currency": "BTC"}
        result = convert_to_rubles(transaction)

        self.assertEqual(result, 100.0)
        mock_get_rate.assert_called_once_with("BTC")

    @patch('utils.get_exchange_rate')
    def test_convert_to_rubles_missing_currency(self, mock_get_rate):
        """Тест: нет поля currency"""
        transaction = {"amount": 100}
        result = convert_to_rubles(transaction)

        self.assertEqual(result, 100.0)
        mock_get_rate.assert_not_called()
