from src.extract import extract_data
from src.validate import validate_data
from src.transform import transform_data
from src.load import load_to_db, load_abc_to_db
from src.logger import setup_logger
from src.analytics.abc import calculate_abc_classification

import logging


def main():

    # Configurar logger
    setup_logger()

    file_path = "data/raw_inventory.csv"
    db_path = "database/inventory.db"

    # 1️⃣ Extract
    df = extract_data(file_path)

    # 2️⃣ Validate
    validate_data(df)

    # 3️⃣ Transform
    df_transformed = transform_data(df)

    # 4️⃣ Load inventory table
    load_to_db(df_transformed, db_path)

    # 5️⃣ Analytics - ABC Classification
    abc_results = calculate_abc_classification(df_transformed)

    print("\n📊 ABC Classification (Top 5):")
    print(abc_results.head())

    # 6️⃣ Guardar ABC en base de datos
    load_abc_to_db(abc_results, db_path)

    print("\n📊 Distribución ABC:")
    print(abc_results["abc_class"].value_counts())

    logging.info("ETL + ABC process completed successfully.")


if __name__ == "__main__":
    main()