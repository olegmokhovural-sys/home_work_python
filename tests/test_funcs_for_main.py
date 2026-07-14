import pytest

from src.funcs_for_main import process_bank_operations, process_bank_search


def test_search_found():
    data = [{"description": "Перевод"}, {"description": "Открытие"}]
    result = process_bank_search(data, "Перевод")
    assert len(result) == 1


def test_search_not_found():
    data = [{"description": "Перевод"}]
    result = process_bank_search(data, "Пополнение")
    assert result == []


def test_search_empty_data():
    result = process_bank_search([], "Перевод")
    assert result == []


def test_search_empty_search():
    data = [{"description": "Перевод"}]
    result = process_bank_search(data, "")
    assert result == []


def test_search_case_insensitive():
    data = [{"description": "перевод"}, {"description": "ПЕРЕВОД"}]
    result = process_bank_search(data, "перевод")
    assert len(result) == 2


def test_count_categories():
    data = [
        {"description": "Перевод"},
        {"description": "Перевод"},
        {"description": "Открытие"},
    ]
    categories = ["Перевод", "Открытие", "Пополнение"]
    result = process_bank_operations(data, categories)
    assert result["Перевод"] == 2
    assert result["Открытие"] == 1
    assert result["Пополнение"] == 0


def test_count_empty_data():
    categories = ["Перевод", "Открытие"]
    result = process_bank_operations([], categories)
    assert result == {"Перевод": 0, "Открытие": 0}


def test_count_empty_categories():
    data = [{"description": "Перевод"}]
    result = process_bank_operations(data, [])
    assert result == {}
