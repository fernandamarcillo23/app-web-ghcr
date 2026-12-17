from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


def celsius_a_fahrenheit(celsius: float) -> float:
    """Convierte grados Celsius a Fahrenheit."""
    return round((celsius * 9 / 5) + 32, 2)


def celsius_a_kelvin(celsius: float) -> float:
    """Convierte grados Celsius a Kelvin."""
    return round(celsius + 273.15, 2)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "app-web-ghcr"}), 200


@app.get("/api/info")
def info():
    return jsonify(
        {
            "app": "Conversor Web Python - Tarea 6.1",
            "version": "1.0.0",
            "registry": "ghcr.io",
        }
    ), 200


@app.get("/api/convertir")
def convertir():
    valor_raw = request.args.get("celsius")
    if valor_raw is None or valor_raw.strip() == "":
        return jsonify({"error": "El parámetro 'celsius' es obligatorio."}), 400

    try:
        celsius = float(valor_raw)
    except ValueError:
        return jsonify({"error": "El parámetro 'celsius' debe ser numérico."}), 400

    if celsius < -273.15:
        return jsonify({"error": "La temperatura no puede ser menor al cero absoluto (-273.15 °C)."}), 400

    return jsonify(
        {
            "celsius": celsius,
            "fahrenheit": celsius_a_fahrenheit(celsius),
            "kelvin": celsius_a_kelvin(celsius),
        }
    ), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
