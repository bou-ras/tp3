"""Tests unitaires de l'API."""
from fastapi.testclient import TestClient

import main
client = TestClient(main.app)


def test_root():
    """Vérifie la route racine."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "it works !"}


def test_addition():
    """Vérifie que /addition retourne la somme."""
    response = client.get("/addition?a=2&b=3")
    assert response.status_code == 200
    assert response.json()["result a+b="] == 5


def test_soustraction():
    """Vérifie que /soustraction retourne le bon résultat."""
    response = client.get("/soustraction?a=5&b=3")
    assert response.status_code == 200
    assert response.json() == {"resultat": 2}


def test_greeting():
    """Vérifie le message de bienvenue."""
    response = client.get("/greeting?name=Ali")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Hello, Ali"
    assert data["developer"] == "Dev2"
    assert "hostname" in data
    assert "IP" in data


def test_current_ip_error(monkeypatch):
    """Vérifie le repli sur 127.0.0.1 en cas d'erreur réseau."""
    class FakeSocket:
        """Socket factice qui échoue à la connexion."""

        def connect(self, _address):
            """Simule une erreur réseau."""
            raise OSError

        def close(self):
            """Ferme le socket factice."""

    monkeypatch.setattr(main.socket, "socket", lambda *_args: FakeSocket())
    assert main.current_ip() == "127.0.0.1"


def test_multiply():
    """Vérifie la multiplication."""
    response = client.post("/multiply", json={"a": 2, "b": 3})
    assert response.status_code == 200
    assert response.json()["result a*b="] == 6


def test_divide():
    """Vérifie la division."""
    response = client.post("/divide", json={"a": 6, "b": 3})
    assert response.status_code == 200
    assert response.json()["result a/b="] == 2


def test_divide_by_zero():
    """Vérifie l'erreur 400 en cas de division par zéro."""
    response = client.post("/divide", json={"a": 6, "b": 0})
    assert response.status_code == 400
    assert response.json()["detail"] == "Division by zero"


def test_list_items():
    """Vérifie la liste des éléments."""
    response = client.get("/items")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert "name" in response.json()[0]


def test_remove_item():
    """Vérifie la suppression d'un élément existant."""
    response = client.delete("/remove/3")
    assert response.status_code == 200
    assert response.json()["deleted"] == 3


def test_remove_item_not_found():
    """Vérifie l'erreur 404 pour un élément inexistant."""
    response = client.delete("/remove/999")
    assert response.status_code == 404
