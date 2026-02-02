from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "f4445aa9f80e22064b6af533a066418d" 
BASE_URL = "https://api.themoviedb.org/3"

@app.route("/")
def index():
    url = f"{BASE_URL}/trending/all/day?api_key={API_KEY}&language=es-MX"
    response = requests.get(url)
    data = response.json()
    peliculas = data.get("results", [])[:10]
    return render_template("index.html", peliculas=peliculas)

@app.route("/search")
def search():
    query = request.args.get("query", "")
    page = int(request.args.get("page", 1))

    url = f"{BASE_URL}/search/multi?api_key={API_KEY}&language=es-MX&query={query}&page={page}"
    response = requests.get(url)
    data = response.json()
    resultados = data.get("results", [])
    return render_template("search.html", peliculeando=resultados, termino=query, pagina=page)

@app.route("/detalle/<tipo>/<int:id>")
def detalle(tipo, id):
    url = f"{BASE_URL}/{tipo}/{id}?api_key={API_KEY}&language=es-MX"
    response = requests.get(url)
    data = response.json()
    reparto_url = f"{BASE_URL}/{tipo}/{id}/credits?api_key={API_KEY}&language=es-MX"
    reparto_response = requests.get(reparto_url)
    reparto_data = reparto_response.json()
    reparto = reparto_data.get("cast", [])[:6]

    return render_template("detalle.html", peliculeando=data, reparto=reparto)


if __name__ == "__main__":
    app.run(debug=True)