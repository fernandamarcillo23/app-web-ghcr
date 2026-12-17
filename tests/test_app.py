import pytest

from app import app, celsius_a_fahrenheit, celsius_a_kelvin


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_funciones_conversion():
    assert celsius_a_fahrenheit(0) == 32.0
    assert celsius_a_fahrenheit(100) == 212.0
    assert celsius_a_kelvin(0) == 273.15
    assert celsius_a_kelvin(-273.15) == 0.0


def test_pagina_inicio_responde_html(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert "Conversor Web en Python" in respuesta.get_data(as_text=True)


def test_health_endpoint(client):
    respuesta = client.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"status": "ok", "service": "app-web-ghcr"}


def test_info_endpoint(client):
    respuesta = client.get("/api/info")
    datos = respuesta.get_json()
    assert respuesta.status_code == 200
    assert datos["registry"] == "ghcr.io"
    assert datos["version"] == "1.0.0"


def test_convertir_temperatura_valida(client):
    respuesta = client.get("/api/convertir?celsius=25")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {
        "celsius": 25.0,
        "fahrenheit": 77.0,
        "kelvin": 298.15,
    }


def test_convertir_sin_parametro_devuelve_400(client):
    respuesta = client.get("/api/convertir")
    assert respuesta.status_code == 400
    assert "error" in respuesta.get_json()


def test_convertir_texto_no_numerico_devuelve_400(client):
    respuesta = client.get("/api/convertir?celsius=abc")
    assert respuesta.status_code == 400
    assert "numérico" in respuesta.get_json()["error"]


def test_convertir_debajo_cero_absoluto_devuelve_400(client):
    respuesta = client.get("/api/convertir?celsius=-300")
    assert respuesta.status_code == 400
    assert "cero absoluto" in respuesta.get_json()["error"]
