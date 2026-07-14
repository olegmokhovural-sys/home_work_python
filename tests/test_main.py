import pytest
from unittest.mock import patch, MagicMock
from src.main import format_date, main


def test_format_date_with_none():
    assert format_date(None) == "Дата не указана"


def test_format_date_with_iso():
    assert format_date("2023-09-05T11:30:32Z") == "05.09.2023"


def test_main_json_choice():
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["1", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_json") as mock_read:
            mock_df = MagicMock()
            mock_df.to_dict.return_value = []
            mock_read.return_value = mock_df
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {}
                    main()
                    mock_read.assert_called_once()


def test_main_csv_choice():
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["2", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_csv") as mock_read:
            mock_df = MagicMock()
            mock_df.to_dict.return_value = []
            mock_read.return_value = mock_df
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {}
                    main()
                    mock_read.assert_called_once()


def test_main_excel_choice():
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["3", "EXECUTED", "нет", "нет", "нет"]
        with patch("src.main.read_excel") as mock_read:
            mock_df = MagicMock()
            mock_df.to_dict.return_value = []
            mock_read.return_value = mock_df
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("src.main.process_bank_operations") as mock_ops:
                    mock_ops.return_value = {}
                    main()
                    mock_read.assert_called_once()


def test_main_empty_transactions():
    with patch("builtins.input") as mock_input:
        mock_input.side_effect = ["1", "EXECUTED"]
        with patch("src.main.read_json") as mock_read:
            mock_df = MagicMock()
            mock_df.to_dict.return_value = [{"state": "CANCELED"}]
            mock_read.return_value = mock_df
            with patch("src.main.filter_by_state") as mock_filter:
                mock_filter.return_value = []
                with patch("builtins.print") as mock_print:
                    main()
                    mock_print.assert_any_call("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
