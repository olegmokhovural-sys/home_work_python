import pandas as pd

transactions_excl = pd.read_excel("src/transactions_excel.xlsx")

if __name__ == '__main__':
    print(transactions_excl.shape)
    print(transactions_excl.head())
else:
    print(f"Файл не найден: {file_path}")