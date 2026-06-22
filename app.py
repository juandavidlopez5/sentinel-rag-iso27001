"""
app.py
======
Interfaz web de Sentinel, construida con Flask.

Qué hace:
---------
Expone el mismo pipeline RAG de 5_chat_rag.py (cargar_vector_store,
construir_llm, responder_pregunta) a través de una página web, en vez
de una terminal. No se reescribe ninguna lógica del RAG aquí — este
archivo solo la "envuelve" en rutas HTTP.

Rutas:
------
  GET  /            -> Sirve la página del chat (templates/chat.html)
  POST /preguntar    -> Recibe una pregunta en JSON y devuelve la
                        respuesta de Sentinel + las páginas citadas

Cómo correr:
------------
  python app.py
  Luego abre http://127.0.0.1:5000 en tu navegador.
"""

from flask import Flask, render_template, request, jsonify
from langchain_core.prompts import ChatPromptTemplate

from config import PROMPT_TEMPLATE, ASISTENTE_NOMBRE, ASISTENTE_ROL
from importlib import import_module

chat_mod = import_module("5_chat_rag")

app = Flask(__name__)

print("Iniciando Sentinel — cargando base de conocimiento y modelo...")
vector_store = chat_mod.cargar_vector_store()
llm = chat_mod.construir_llm()
prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
print("[OK] Sentinel listo para recibir preguntas.")


@app.route("/")
def index():
    """Sirve la página principal del chat."""
    return render_template(
        "chat.html",
        asistente_nombre=ASISTENTE_NOMBRE,
        asistente_rol=ASISTENTE_ROL,
    )


@app.route("/preguntar", methods=["POST"])
def preguntar():
    """
    Recibe { "pregunta": "..." } y devuelve:
    { "respuesta": "...", "paginas": [3, 4, 7] }
    """
    datos = request.get_json(silent=True) or {}
    pregunta = (datos.get("pregunta") or "").strip()

    if not pregunta:
        return jsonify({"error": "La pregunta no puede estar vacía."}), 400

    resultado = chat_mod.responder_pregunta(
        pregunta, vector_store, llm, prompt_template
    )

    return jsonify({
        "respuesta": resultado["respuesta"],
        "paginas": resultado["paginas"],
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
