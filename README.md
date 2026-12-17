# Conversor Web en Python — Tarea 6.1 (Pytest + Docker + GHCR)

Aplicación web desarrollada en **Python (Flask)**, validada con pruebas unitarias en **Pytest**, empaquetada con **Docker** y publicada automáticamente en **GitHub Container Registry (GHCR)** mediante **GitHub Actions**.

## Estructura del proyecto

```text
app-web-ghcr/
├── .github/
│   └── workflows/
│       └── workflow.yml      # Pipeline CI/CD: Pytest -> Build & Push a GHCR
├── templates/
│   └── index.html            # Interfaz web HTML
├── tests/
│   └── test_app.py           # Pruebas unitarias con Pytest
├── app.py                    # Aplicación web Flask
├── Dockerfile                # Imagen Docker de producción (Gunicorn)
├── pytest.ini
├── requirements.txt
└── requirements-dev.txt
```

## Endpoints disponibles

- `GET /`: Interfaz web interactiva del conversor de temperaturas (°C → °F y K).
- `GET /health`: Estado del servicio (`{"status": "ok", "service": "app-web-ghcr"}`).
- `GET /api/info`: Metadatos de la aplicación.
- `GET /api/convertir?celsius=25`: Convierte °C a °F y Kelvin en formato JSON.

## Ejecución local y pruebas con Pytest

```bash
python -m venv .venv
# En Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pytest -v
```

## Construcción y prueba con Docker

```bash
docker build -t app-web-ghcr:local .
docker run -d -p 5000:5000 --name app-web app-web-ghcr:local
```

## Descarga desde GitHub Container Registry (GHCR)

```bash
docker pull ghcr.io/fernandamarcillo23/app-web-ghcr:latest
docker run -d -p 5000:5000 ghcr.io/fernandamarcillo23/app-web-ghcr:latest
```
