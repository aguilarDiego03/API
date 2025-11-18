from flask import Flask, render_template, request, flash
import requests

app = Flask(__name__)
app.secret_key = "clave_secreta_para_flash"

API_KEY = "KEt2KxXrP5arcpqYARbhnpuR2wrD2UlzH6IGTnxb"
API_URL = "https://api.nal.usda.gov/fdc/v1/foods/search"

@app.route("/", methods=["GET", "POST"])
def index():
    foods = []
    query = None

    if request.method == "POST":
        query = request.form.get("query", "").strip()

        if not query:
            flash("Por favor, escribe un alimento para buscar.", "warning")
        else:
            params = {
                "api_key": API_KEY,
                "query": query,
                "pageSize": 9
            }

            try:
                response = requests.get(API_URL, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()
                foods = data.get("foods", [])

                if not foods:
                    flash(f"No se encontraron resultados para '{query}'.", "info")

            except requests.exceptions.RequestException:
                flash("Error al conectar con la API.", "danger")

    return render_template("resultado.html", foods=foods, query=query)
    

if __name__ == "__main__":
    app.run(debug=True)

