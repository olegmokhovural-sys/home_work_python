import pandas as pd


def get_transactions_list():
    """
    Считывает финансовые операции из CSV и возвращает список словарей.

    """
    transactions_csv = pd.read_csv("src/transactions.csv")
    transactions_list = transactions_csv.to_dict(orient="records")
    return transactions_list


if __name__ == "__main__":
    transactions = get_transactions_list()

    print(f"Количество транзакций: {len(transactions)}")
    print("Первые 5 транзакций:")
    print(transactions[:5])
