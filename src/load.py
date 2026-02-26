import sqlite3
import logging
import os

def load_to_db(df, db_path):

    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(db_path)

    df.to_sql("inventory", conn, if_exists="replace", index=False)

    conn.close()

    logging.info("Data loaded into SQLite successfully.")


def load_abc_to_db(df_abc, db_path):

    conn = sqlite3.connect(db_path)

    df_abc.to_sql(
        "abc_classification",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()    