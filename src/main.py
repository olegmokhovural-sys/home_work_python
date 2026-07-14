import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from pandas import read_csv, read_excel, read_json

from src.funcs_for_main import process_bank_operations, process_bank_search
from src.masks import mask_account_number, mask_card_number
from src.processing import filter_by_state


def format_date(date):
    """Универсальное форматирование даты в формат ДД.ММ.ГГГГ."""
    if not date:
        return "Дата не указана"

    # Если это объект datetime или Timestamp
    if hasattr(date, "strftime"):
        return date.strftime("%d.%m.%Y")

    # Если это строка
    if isinstance(date, str):
        if "T" in date:
            parts = date.split("T")[0].split("-")
            return f"{parts[2]}.{parts[1]}.{parts[0]}"
        return date

    # Если это что-то другое (например, int)
    return str(date)


def main():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    csv_path = os.path.join(base_dir, "src", "transactions.csv")
    excel_path = os.path.join(base_dir, "src", "transactions_excel.xlsx")
    json_path = os.path.join(base_dir, "data", "operations.json")

    while True:
        print("Выберите необходимый пункт меню:")
        print("1. Получить информацию о транзакциях из JSON-файла")
        print("2. Получить информацию о транзакциях из CSV-файла")
        print("3. Получить информацию о транзакциях из XLSX-файла")

        choice = input("Укажите нужную цифру: ")

        if choice == "1":
            print("Для обработки выбран JSON-файл.")
            df = read_json(json_path)
            transactions = df.to_dict(orient="records")
            break
        elif choice == "2":
            print("Для обработки выбран CSV-файл.")
            df = read_csv(csv_path)
            transactions = df.to_dict(orient="records")
            break
        elif choice == "3":
            print("Для обработки выбран XLSX-файл.")
            df = read_excel(excel_path)
            transactions = df.to_dict(orient="records")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

    valid_statuses = ["EXECUTED", "CANCELED", "PENDING"]

    while True:
        print("Введите статус, по которому необходимо выполнить фильтрацию.")
        status = input("Доступные для фильтровки статусы: EXECUTED, CANCELED, PENDING: ").upper()
        if status in valid_statuses:
            print(f'Операции отфильтрованы по статусу "{status}"')
            filtered_transactions = filter_by_state(transactions, status)
            break
        else:
            print(f'Статус операции "{status}" недоступен.')

    if not filtered_transactions:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")
        return

    if input("Отсортировать операции по дате? Да/Нет: ").lower() == "да":
        sort_order = input("Отсортировать по возрастанию или по убыванию?: ").lower()
        reverse = sort_order == "по убыванию"
        filtered_transactions.sort(key=lambda x: str(x.get("date", "")), reverse=reverse)

    if input("Выводить только рублевые транзакции? Да/Нет: ").lower() == "да":
        filtered_transactions = [t for t in filtered_transactions if str(t.get("currency_code", "")).lower() == "rub"]

    if input("Отфильтровать список транзакций по определенному слову в описании? Да/Нет: ").lower() == "да":
        keyword = input("Введите слово для фильтрации: ")
        filtered_transactions = process_bank_search(filtered_transactions, keyword)

    categories = ["Открытие вклада", "Перевод с карты на карту", "Перевод организации", "Перевод со счета на счет"]
    category_counts = process_bank_operations(filtered_transactions, categories)

    print("Подсчет операций по категориям:")
    for category, count in category_counts.items():
        print(f"{category}: {count} операций")

    if filtered_transactions:
        print(f"\nВсего банковских операций в выборке: {len(filtered_transactions)}")
        print("Распечатываю итоговый список транзакций...\n")

        for transaction in filtered_transactions:
            # Форматируем дату универсальной функцией
            date = format_date(transaction.get("date"))

            description = transaction.get("description", "Описание отсутствует")
            from_account = mask_account_number(transaction.get("from", "Не указан"))
            to_account = mask_account_number(transaction.get("to", "Не указан"))
            amount = transaction.get("amount", "Нет суммы")
            currency = transaction.get("currency_code", "Нет валюты")

            print(f"{date} {description}")
            print(f"{from_account} -> {to_account}")
            print(f"Сумма: {amount} {currency}")
            print("-" * 50)
    else:
        print("Не найдено ни одной транзакции, подходящей под ваши условия фильтрации")


if __name__ == "__main__":
    main()
