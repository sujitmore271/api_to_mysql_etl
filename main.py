import requests

def extract_users():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    response.raise_for_status()

    return response.json()

if __name__ =="__main__":
    data = extract_users()
    print(data[0])