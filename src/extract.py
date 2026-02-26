import pandas as pd
import logging

def extract_data(file_path):
    try:
        df = pd.read_csv(file_path)
        logging.info(f"Data extracted successfully. Rows: {len(df)}")
        return df
    except Exception as e:
        logging.error(f"Extraction failed: {e}")
        raise