import pytest
from unittest.mock import patch
from src.main import main


def test_main_json_choice():
    """Тест: выбор JSON-файла."""
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["1", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_json") as mock_read:
            mock_read.return_value = []
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {}
                    main()
                    mock_read.assert_called_once()


def test_main_csv_choice():
    """Тест: выбор CSV-файла."""
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["2", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_csv") as mock_read:
            mock_read.return_value = []
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {}
                    main()
                    mock_read.assert_called_once()


def test_main_excel_choice():
    """Тест: выбор XLSX-файла."""
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["3", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_excel") as mock_read:
            mock_read.return_value = []
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {}
                    main()
                    mock_read.assert_called_once()


def test_main_invalid_choice():
    """Тест: неверный выбор в меню."""
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["5", "1", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_json") as mock_read:
            mock_read.return_value = []
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {}
                    main()
                    mock_read.assert_called_once()


def test_main_empty_transactions():
    """Тест: нет транзакций после фильтрации."""
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["1", "EXECUTED"]
        with patch("src.main.read_json") as mock_read:
            mock_read.return_value = [{"state": "CANCELED"}]
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("builtins.print") as mock_print:
                    main()
                    mock_print.assert_any_call("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")


def test_main_display_transactions():
    """Тест: вывод транзакций."""
    data = [
        {
            "state": "EXECUTED",
            "date": "2023-09-05T11:30:32Z",
            "description": "Перевод организации",
            "from": "Счет 58803664561298323391",
            "to": "Счет 39745660563456619397",
            "amount": "16210",
            "currency_code": "PEN"
        }
    ]
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["1", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_json") as mock_read:
            mock_read.return_value = data
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = data
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {"Перевод организации": 1}
                    with patch("src.main.mask_account_number") as mock_mask:
                        mock_mask.side_effect = ["Счет **23391", "Счет **19397"]
                        with patch("builtins.print") as mock_print:
                            main()
                            mock_print.assert_any_call("05.09.2023 Перевод организации")
                            mock_print.assert_any_call("Счет **23391 -> Счет **19397")
                            mock_print.assert_any_call("Сумма: 16210 PEN")