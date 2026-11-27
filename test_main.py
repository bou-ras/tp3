"""Tests unitaires de l'API."""
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_soustraction():
    """Vérifie que /soustraction retourne le bon résultat."""
    response = client.get("/soustraction?a=5&b=3")
    assert response.status_code == 200
    assert response.json() == {"resultat": 2}
