from utils import auth


def login_and_get_ciclos(username, password):
    if not auth.login(username, password):
        return False, "Credenciales incorrectas"
    
    response = auth.get("/ciclos-abiertos/")
    if response.status_code == 200:
        return True, response.json()
    else:
        return False, f"Error del servidor: {response.status_code}"
