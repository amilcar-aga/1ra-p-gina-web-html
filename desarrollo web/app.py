from flask import Flask, render_template
app = Flask(__name__)

nombre = "Amilcar"

@app.route("/")
def index():
    return render_template("index.html", envio_nombre=nombre)
@app.route("/16")
def segunda():
    return render_template("otro.html")
@app.route("/random_fact")
def random_fact():
    return render_template("arroz.html")

app.run()