import requests
import pandas as pd
import mysql.connector

#extract users
def extract_users():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    response.raise_for_status()

    return response.json()


#transform data
def transform_users(raw_data):
    df = pd.DataFrame(raw_data)
    df['city'] = df['address'].apply(lambda x : x['city'])
    df["company_name"] = df["company"].apply(lambda x: x["name"])

    df = df[["id", "name", "email", "city", "company_name"]]

    return df


#load data
def load_users(df):
    conn = mysql.connector.connect(
        host = "127.0.0.1",
        port = 3306,
        user = "root",
        password = "sujitmore_2305",
        database = "etl_project"
    )
    
    cursor = conn.cursor()

    insert_query = """
    INSERT INTO users(id , name , email , city , company_name)
    VALUES (%s,%s,%s,%s,%s)
                    """
    for _, row in df.iterrows():
        cursor.execute(insert_query , tuple(row))

    conn.commit()
    conn.close()

#logging
import logging

logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)



if __name__ == "__main__":
    logging.info("ETL job started")

    try:
        raw_data = extract_users()
        logging.info("Extraction completed")

        df = transform_users(raw_data)
        logging.info("Transformation completed")

        load_users(df)
        logging.info("Load completed successfully")

    except Exception as e:
        logging.error(f"ETL failed: {e}")

    logging.info("ETL job finished")