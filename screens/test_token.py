import requests

API_URL = "http://localhost:8000/api"
USERNAME = "diego"
PASSWORD = "123"

def login_and_get_token():
    url = f"{API_URL}/login/"
    data = {
        "username": USERNAME,
        "password": PASSWORD
    }

    response = requests.post(url, json=data)
    if response.status_code == 200:
        tokens = response.json()
        access_token = tokens.get("access")
        print("[✓] Login exitoso.")
        print("Access Token:", access_token)
        return access_token
    else:
        print("[✗] Error en login:", response.status_code, response.text)
        return None

def fetch_actividades(access_token):
    url = f"{API_URL}/ciclo/1/actividades-timeline/"
    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    response = requests.get(url, headers=headers)
    print("\n[✓] Respuesta del endpoint:")
    print("Status Code:", response.status_code)
    print("JSON:", response.json())

if __name__ == "__main__":
    token = login_and_get_token()
    if token:
        fetch_actividades(token)
