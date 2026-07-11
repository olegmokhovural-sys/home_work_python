import pandas as pd

transactions_csv = pd.read_csv("src/transactions.csv")

if __name__ == '__main__':
    print(transactions_csv.shape)
    print(transactions_csv.head())
else:
    print(f"Файл не найден: {file_path}")