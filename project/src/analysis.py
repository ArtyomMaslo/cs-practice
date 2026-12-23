import os
from load_data import load_rows

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def to_float(x):
    try:
        return float(x)
    except (ValueError, TypeError):
        return 0.0

def count_rows(rows):
    return len(rows)

def total_sales(rows):
    return sum(to_float(r.get("Sales")) for r in rows)

def sales_by_category(rows):
    res = {}
    for r in rows:
        cat = r.get("Category", "unknown")
        res[cat] = res.get(cat, 0.0) + to_float(r.get("Sales"))
    return res

def best_category(rows):
    by_cat = sales_by_category(rows)
    if not by_cat:
        return "нет данных"
    return max(by_cat, key=by_cat.get)

def sales_by_month(rows):
    res = {}
    for r in rows:
        date = r.get("Order Date") or ""
        parts = date.split("/")
        if len(parts) == 3:
            month = parts[0].zfill(2)
            res[month] = res.get(month, 0.0) + to_float(r.get("Sales"))
    return res

def sales_by_region(rows):
    res = {}
    for r in rows:
        reg = r.get("Region", "unknown")
        res[reg] = res.get(reg, 0.0) + to_float(r.get("Sales"))
    return res

def avg_check(rows):
    if not rows:
        return 0.0
    return total_sales(rows) / len(rows)

def main():
    rows = load_rows()
    by_cat = sales_by_category(rows)
    by_month = sales_by_month(rows)
    by_region = sales_by_region(rows)

    lines = [
        f"Строк в файле: {count_rows(rows)}",
        f"Общая выручка: {total_sales(rows):.2f} руб.",
        f"Самая доходная категория: {best_category(rows)}",
        f"Выручка в январе: {by_month.get('01', 0.0):.2f} руб.",
        f"Выручка в регионе East: {by_region.get('East', 0.0):.2f} руб.",
        f"Средний чек: {avg_check(rows):.2f} руб.",
    ]

    out_path = os.path.join(BASE, "results", "answers.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    for line in lines:
        print(line)

if __name__ == "__main__":
    main()
