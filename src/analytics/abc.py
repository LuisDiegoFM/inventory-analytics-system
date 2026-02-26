import pandas as pd

def calculate_abc_classification(df):

    # 1️⃣ Calcular valor anual por producto
    product_value = (
        df.groupby("product_id")
        .agg({
            "units_sold": "sum",
            "unit_price": "mean"
        })
        .reset_index()
    )

    product_value["annual_value"] = (
        product_value["units_sold"] * product_value["unit_price"]
    )

    # 2️⃣ Ordenar de mayor a menor
    product_value = product_value.sort_values(
        by="annual_value",
        ascending=False
    )

    # 3️⃣ Calcular porcentaje acumulado
    total_value = product_value["annual_value"].sum()

    product_value["cumulative_pct"] = (
        product_value["annual_value"].cumsum() / total_value
    )

    # 4️⃣ Asignar clase ABC
    def assign_class(x):
        if x <= 0.80:
            return "A"
        elif x <= 0.95:
            return "B"
        else:
            return "C"

    product_value["abc_class"] = product_value["cumulative_pct"].apply(assign_class)

    return product_value