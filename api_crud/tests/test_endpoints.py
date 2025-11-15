import sys
import os

# garante que o pytest veja a pasta app
sys.path.append(os.path.abspath("."))

from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_criar_e_listar_usuarios():
    response = client.post("/usuarios/", json={
        "nome": "Maria",
        "email": "maria@gmail.com"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["nome"] == "Maria"

    response = client.get("/usuarios/")
    assert response.status_code == 200
    usuarios = response.json()
    assert len(usuarios) > 0
