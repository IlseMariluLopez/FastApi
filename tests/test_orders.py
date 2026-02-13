
def obtener_token(client):

    response = client.post(
        "/auth/login",
        json={
            "username": "admin",
            "password": "1234"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def test_crear_order(client):

    token = obtener_token(client)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    data = {
        "producto": "Laptop",
        "cantidad": 1,
        "precio": 15000
    }

    response = client.post(
        "/orders/",
        json=data,
        headers=headers
    )

    assert response.status_code == 200


def test_listar_orders(client):

    token = obtener_token(client)

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = client.get(
        "/orders/",
        headers=headers
    )

    assert response.status_code == 200
