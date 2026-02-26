import logging

def validate_data(df):

    if df.isnull().sum().sum() > 0:
        logging.warning("Dataset contains null values.")

    if (df['units_sold'] < 0).any():
        logging.error("Negative sales detected.")
        raise ValueError("Invalid sales values.")

    if (df['unit_price'] < df['unit_cost']).any():
        logging.warning("Price lower than cost detected.")

    logging.info("Data validation completed.")
    return True