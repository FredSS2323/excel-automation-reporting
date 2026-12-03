
import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd


PRODUCTS = [
    ("Notebook", "Informática", 3500.00),
    ("Mouse", "Periféricos", 80.00),
    ("Teclado", "Periféricos", 150.00),
    ("Monitor", "Informática", 1200.00),
    ("Headset", "Áudio", 250.00),
    ("Webcam", "Acessórios", 180.00),
    ("SSD", "Armazenamento", 400.00),
]

SELLERS = [
    "Carlos",
    "Mariana",
    "João",
    "Fernanda",
    "Roberto",
]


def generate_sales(
    quantity: int = 100,
    seed: int = 42
) -> pd.DataFrame:

    if quantity <= 0:
        raise ValueError("A quantidade deve ser maior que zero.")

    rng = random.Random(seed)

    sales = []

    start_date = datetime(2026, 1, 1)

    for sale_id in range(1, quantity + 1):

        product, category, price = rng.choice(PRODUCTS)

        sale_date = start_date + timedelta(
            days=rng.randint(0, 330)
        )

        sales.append({
            "id_venda": sale_id,
            "data": sale_date.strftime("%Y-%m-%d"),
            "produto": product,
            "categoria": category,
            "quantidade": rng.randint(1, 10),
            "preco_unitario": price,
            "vendedor": rng.choice(SELLERS),
        })

    return pd.DataFrame(sales)


def save_sales_excel(
    df: pd.DataFrame,
    output_path: str = "data/sample_sales.xlsx"
) -> Path:

    path = Path(output_path)

    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_excel(path, index=False, engine="openpyxl")

    return path


if __name__ == "__main__":

    sales = generate_sales(quantity=200)

    output = save_sales_excel(sales)

    print(f"Planilha criada com sucesso: {output}")
    print(f"Total de registros: {len(sales)}")
