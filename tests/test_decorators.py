import os

import pytest

from src.decorators import log


def test_log_success_to_console(capsys):
    """Тест: успешное выполнение функции - лог в консоль"""

    @log()
    def add(a, b):
        return a + b

    result = add(3, 5)

    assert result == 8


def test_log_error_to_console(capsys):
    """Тест: функция с ошибкой - лог ошибки в консоль"""

    @log()
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


def test_log_success_to_file():
    """Тест: успешное выполнение функции - лог в файл"""

    filename = "test_success.txt"

    if os.path.exists(filename):
        os.remove(filename)

    @log(filename=filename)
    def subtract(a, b):
        return a - b

    result = subtract(10, 3)

    assert result == 7


def test_log_error_to_file():
    """Тест: функция с ошибкой - лог ошибки в файл"""

    filename = "test_error.txt"

    if os.path.exists(filename):
        os.remove(filename)

    @log(filename=filename)
    def divide_numbers(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide_numbers(100, 0)

    assert os.path.exists(filename)
