from src.extract import extract_data
from validate import validate_data
from transform import transform_data
from load import load_to_db
from logger import setup_logger
import logging

def main():

    setup_logger()

    file_path = "data/raw_inventory.csv"
    db_path = "database/inventory.db"

    df = extract_data(file_path)

    validate_data(df)

    df_transformed = transform_data(df)

    print("\nColumnas disponibles:")
    print(df_transformed.columns)

    load_to_db(df_transformed, db_path)

    logging.info("ETL process completed successfully.")

if __name__ == "__main__":
    main()