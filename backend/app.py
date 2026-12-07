
from flask import Flask, request, jsonify
from flask_cors import CORS
from extractor import extraer_texto

app = Flask(__name__)
CORS(app)

app.config["MAX_CONTENT_LENGTH"] = 15 * 1024 * 1024


@app.route("/")
def inicio():
    return jsonify({
        "nombre": "AI Document Analyzer",
        "estado": "Backend funcionando"
    })


@app.route("/api/documento", methods=["POST"])
def procesar_documento():

    if "archivo" in request.files:
        archivo = request.files["archivo"]

        if not archivo.filename:
            return jsonify({"error": "Selecciona un documento"}), 400

        try:
            texto = extraer_texto(archivo)
        except ValueError as error:
            return jsonify({"error": str(error)}), 400
        except Exception:
            return jsonify({"error": "No se pudo leer el documento"}), 400

    elif "texto" in request.form:
        texto = request.form.get("texto", "")

    else:
        return jsonify({
            "error": "Envía un documento o pega un texto"
        }), 400

    if not texto.strip():
        return jsonify({
            "error": "El documento no contiene texto procesable"
        }), 400

    return jsonify({
        "mensaje": "Documento procesado correctamente",
        "texto": texto,
        "total_caracteres": len(texto),
        "total_palabras": len(texto.split())
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
