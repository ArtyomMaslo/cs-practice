import csv
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(BASE, "data", "source.csv")

def load_rows(path=PATH):
    rows = []
    with open(path, encoding="latin-1") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

if __name__ == "__main__":
    rows = load_rows()
    print("Строк прочитано:", len(rows))
    print("Первая строка:", rows[0] if rows else "нет данных")
