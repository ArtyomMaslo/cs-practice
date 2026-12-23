import os
import numpy as np
from load_data import load_rows

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def to_float(x):
    try:
        return float(x)
    except (ValueError, TypeError):
        return 0.0

def main():
    rows = load_rows()

    sales = np.array([to_float(r.get("Sales")) for r in rows])
    quantity = np.array([to_float(r.get("Quantity")) for r in rows])

    print("Форма массива sales:", sales.shape)
    print("Среднее:", sales.mean())
    print("Максимум:", sales.max())

    above_average = sales[sales > sales.mean()]
    print("Выше среднего:", len(above_average))

    table = np.array([[s, q] for s, q in zip(sales, quantity)])
    print("Форма таблицы:", table.shape)
    print("Срез первые 3 строки и 2 столбца:")
    print(table[:3, :2])

if __name__ == "__main__":
    main()
