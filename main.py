import requests
import pandas as pd

def extract_users():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    response.raise_for_status()

    return response.json()

def transform_users(raw_data):
    df = pd.DataFrame(raw_data)
    df['city'] = df['address'].apply(lambda x : x['city'])
    df["company_name"] = df["company"].apply(lambda x: x["name"])

    df = df[["id", "name", "email", "city", "company_name"]]

    return df

if __name__ =="__main__":
    raw_data = extract_users()
    
    df = transform_users(raw_data)
    print(df.head())