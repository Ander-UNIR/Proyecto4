from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return "Hola, soy el Proyecto Entregable 4 de Ander Marin"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)