from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from src.read_csv import get_transactions_list


# Проверка, что функция возвращает список словарей
@patch("pandas.read_csv")
def test_get_transactions_list_returns_list(mock_read_csv):
    test_data = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"], "amount": [100, 200]})
    mock_read_csv.return_value = test_data

    result = get_transactions_list()

    assert isinstance(result, list)
    assert len(result) == 2


# Проверка, что данные преобразуются правильно
@patch("pandas.read_csv")
def test_get_transactions_list_correct_data(mock_read_csv):
    test_data = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"], "amount": [100, 200]})
    mock_read_csv.return_value = test_data

    result = get_transactions_list()

    assert isinstance(result[0], dict)
    assert result[0]["id"] == 1
    assert result[0]["name"] == "Alice"
    assert result[0]["amount"] == 100
    assert result[1]["id"] == 2
    assert result[1]["name"] == "Bob"
    assert result[1]["amount"] == 200


# Проверка при пустом файле
@patch("pandas.read_csv")
def test_get_transactions_list_empty_file(mock_read_csv):
    test_data = pd.DataFrame()
    mock_read_csv.return_value = test_data

    result = get_transactions_list()

    assert isinstance(result, list)
    assert len(result) == 0
