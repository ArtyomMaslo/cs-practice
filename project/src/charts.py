import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from load_data import load_rows
from analysis import sales_by_category, sales_by_month, to_float

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARTS = os.path.join(BASE, "charts")
os.makedirs(CHARTS, exist_ok=True)

def main():
    rows = load_rows()
    by_cat = sales_by_category(rows)
    by_month = sales_by_month(rows)

    by_cat = {(k if k is not None else "unknown"): v for k, v in by_cat.items()}
    by_month = {(k if k is not None else "unknown"): v for k, v in by_month.items()}

    # 1. Линия по месяцам
    months = sorted(by_month.keys())
    values = [by_month[m] for m in months]
    fig, ax = plt.subplots()
    ax.plot(months, values, marker="o")
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, руб.")
    fig.savefig(os.path.join(CHARTS, "line_by_month.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы по категориям
    cats = sorted(by_cat.keys())
    cat_vals = [by_cat[c] for c in cats]
    fig, ax = plt.subplots()
    ax.bar(cats, cat_vals)
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, руб.")
    fig.savefig(os.path.join(CHARTS, "bar_by_category.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма Sales
    sales = [to_float(r.get("Sales")) for r in rows if to_float(r.get("Sales")) > 0]
    fig, ax = plt.subplots()
    ax.hist(sales, bins=30)
    ax.set_title("Распределение продаж")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Количество")
    fig.savefig(os.path.join(CHARTS, "hist_sales.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Scatter Sales vs Quantity
    pairs = [(to_float(r.get("Sales")), to_float(r.get("Quantity")))
             for r in rows if to_float(r.get("Sales")) > 0]
    xs = [p[0] for p in pairs]
    ys = [p[1] for p in pairs]
    fig, ax = plt.subplots()
    ax.scatter(xs, ys, alpha=0.3, s=8)
    ax.set_title("Sales и Quantity")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Quantity")
    fig.savefig(os.path.join(CHARTS, "scatter_sales_quantity.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("Графики сохранены в", CHARTS)

if __name__ == "__main__":
    main()
