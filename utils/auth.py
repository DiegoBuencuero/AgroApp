import requests

# Variables globales para guardar los tokens en memoria
access_token = None
refresh_token = None

# Dirección base de tu API
API_URL = "http://localhost:8000/api"

def login(username, password):
    global access_token, refresh_token

    url = f"{API_URL}/login/"
    data = {"username": username, "password": password}

    response = requests.post(url, json=data)

    if response.status_code == 200:
        tokens = response.json()
        access_token = tokens.get("access")
        refresh_token = tokens.get("refresh")
        print("Login response JSON:", tokens)  # ✅ Ahora sí, dentro del if
        print("Access token obtenido:", access_token)
        return True
    else:
        print("Login fallido. Código:", response.status_code)
        print("Respuesta:", response.text)
        return False

def get_auth_headers():
    if access_token and isinstance(access_token, str):
        return {"Authorization": f"Bearer {access_token}"}
    print("⚠️ Token no válido al generar headers")
    return {}

def refresh_access_token():
    global access_token

    url = f"{API_URL}/login/refresh"
    data = {"refresh": refresh_token}

    response = requests.post(url, json=data)
    if response.status_code == 200:
        access_token = response.json().get("access")
        print("🔄 Nuevo access token:", access_token)
        return True
    return False

def get(url):
    headers = get_auth_headers()
    response = requests.get(f"{API_URL}{url}", headers=headers)

    if response.status_code == 401:
        if refresh_access_token():
            headers = get_auth_headers()
            response = requests.get(f"{API_URL}{url}", headers=headers)
    return response
