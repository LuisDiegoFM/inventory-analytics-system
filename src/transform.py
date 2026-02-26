import pandas as pd
import logging

def transform_data(df):

    df['date'] = pd.to_datetime(df['date'])

    df['revenue'] = df['units_sold'] * df['unit_price']
    df['inventory_value'] = df['inventory_level'] * df['unit_cost']

    df['profit'] = df['revenue'] - (df['units_sold'] * df['unit_cost'])

    logging.info("Transformation completed.")

    return df