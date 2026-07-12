from unittest.mock import MagicMock, patch

import pandas as pd
import pytest

from src.read_excl import get_transactions_from_excel


@patch("pandas.read_excel")
def test_get_transactions_from_excel_returns_list(mock_read_excel):
    """Тест проверяет, что функция возвращает список словарей"""
    test_data = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"], "amount": [100, 200]})
    mock_read_excel.return_value = test_data

    result = get_transactions_from_excel()

    assert isinstance(result, list)
    assert len(result) == 2


@patch("pandas.read_excel")
def test_get_transactions_from_excel_correct_data(mock_read_excel):
    """Тест проверяет, что данные преобразуются в словари"""
    test_data = pd.DataFrame({"id": [1, 2], "name": ["Alice", "Bob"], "amount": [100, 200]})
    mock_read_excel.return_value = test_data

    result = get_transactions_from_excel()

    assert isinstance(result[0], dict)
    assert result[0]["id"] == 1
    assert result[0]["name"] == "Alice"
    assert result[0]["amount"] == 100
    assert result[1]["id"] == 2
    assert result[1]["name"] == "Bob"
    assert result[1]["amount"] == 200


@patch("pandas.read_excel")
def test_get_transactions_from_excel_empty_file(mock_read_excel):
    """Тест проверяет, что функция работает с пустым файлом"""
    test_data = pd.DataFrame()
    mock_read_excel.return_value = test_data

    result = get_transactions_from_excel()

    assert isinstance(result, list)
    assert len(result) == 0


@patch("pandas.read_excel")
def test_get_transactions_from_excel_file_not_found(mock_read_excel):
    """Тест проверяет обработку ошибки при отсутствии файла"""
    mock_read_excel.side_effect = FileNotFoundError("File not found")

    with pytest.raises(FileNotFoundError):
        get_transactions_from_excel()
