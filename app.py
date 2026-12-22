"""Servidor web de Things3D. Ejecuta: python app.py"""
import mimetypes
import socket
import threading
import webbrowser

from flask import Flask, abort, jsonify, send_from_directory
from waitress import serve

from modelos import MODELOS, catalogo

# En algunos Windows el registro asigna otro tipo a .js y el navegador lo bloquea.
mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/css", ".css")

app = Flask(__name__, static_folder="web", static_url_path="/web")
app.json.sort_keys = False


@app.get("/")
def inicio():
    return send_from_directory("web", "index.html")


@app.get("/api/modelos")
def lista_modelos():
    return jsonify(catalogo())


@app.get("/api/modelos/<nombre>")
def modelo(nombre):
    if nombre not in MODELOS:
        abort(404)
    return jsonify(MODELOS[nombre]())


def puerto_libre(preferido=5000):
    for puerto in range(preferido, preferido + 50):
        with socket.socket() as s:
            s.settimeout(0.3)
            if s.connect_ex(("127.0.0.1", puerto)) == 0:
                continue  # ya hay un programa usandolo
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", puerto))
                return puerto
            except OSError:
                continue
    raise SystemExit("No se encontro un puerto libre.")


if __name__ == "__main__":
    puerto = puerto_libre()
    url = f"http://127.0.0.1:{puerto}"
    print(f"\n  Things3D listo en {url}")
    print("  Deja esta ventana abierta. Para salir, cierrala o presiona Ctrl+C.\n")
    threading.Timer(1.0, webbrowser.open, [url]).start()
    serve(app, host="127.0.0.1", port=puerto, threads=8)
