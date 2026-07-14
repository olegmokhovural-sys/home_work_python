import pandas as pd
import os


def get_transactions_from_csv(file_path=None):
    """
    Считывает финансовые операции из CSV и возвращает список словарей.

    Args:
        file_path (str, optional): Путь к CSV файлу.
        Если не указан, используется путь по умолчанию.

    Returns:
        list: Список словарей с транзакциями.
    """
    if file_path is None:
        # Определяем путь к файлу относительно текущего файла
        base_dir = os.path.dirname(os.path.dirname(__file__))
        file_path = os.path.join(base_dir, "src", "transactions.csv")

    try:
        transactions_csv = pd.read_csv(file_path)
        transactions_list = transactions_csv.to_dict(orient="records")
        return transactions_list
    except FileNotFoundError:
        print(f"Файл {file_path} не найден.")
        return []
    except Exception as e:
        print(f"Ошибка при чтении файла: {e}")
        return []


if __name__ == "__main__":
    transactions = get_transactions_from_csv()
    print(f"Количество транзакций: {len(transactions)}")
    if transactions:
        print("Первые 5 транзакций:")
        print(transactions[:5])
