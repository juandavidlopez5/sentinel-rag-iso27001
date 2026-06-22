"""
5_chat_rag.py
=============
PASO 5 del pipeline RAG: Bucle conversacional con Sentinel.

Qué hace:
---------
Este es el script que ejecutas para "hablar" con la norma NTC-ISO/IEC
27001. Por cada pregunta que escribas:

  1. RETRIEVAL: convierte tu pregunta en un embedding y busca en
     ChromaDB los fragmentos del documento más parecidos en
     significado.
  2. PROMPT AUMENTADO: junta esos fragmentos + tu pregunta + las
     instrucciones de comportamiento de Sentinel, en un solo texto.
  3. GENERACIÓN: envía ese prompt al LLM (Groq) para que redacte la
     respuesta final.
  4. CITAS: muestra al final de la respuesta las páginas del PDF de
     donde salió la información, para que la respuesta sea trazable.

Requisitos antes de correr este script:
  - Haber corrido 4_guardar_chromadb.py al menos una vez (para que
    exista la base vectorial en disco).
  - Tener un archivo .env en esta misma carpeta con tu key de Groq:
        GROQ_API_KEY=xxxxxxxxxxxxxx
"""

import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

from config import (
    PERSIST_DIR,
    COLLECTION_NAME,
    GROQ_MODEL,
    LLM_TEMPERATURE,
    ASISTENTE_NOMBRE,
    ASISTENTE_ROL,
    PROMPT_TEMPLATE,
)
from importlib import import_module

obtener_modelo_embeddings = import_module("3_generar_embeddings").obtener_modelo_embeddings

load_dotenv()


def cargar_vector_store():
    """Abre la base vectorial ya construida (no la recalcula)."""
    embeddings_model = obtener_modelo_embeddings()
    vector_store = Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings_model,
        collection_name=COLLECTION_NAME,
    )
    return vector_store


def construir_llm():
    """Crea el cliente del LLM de Groq."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "No se encontró GROQ_API_KEY. Crea un archivo .env en esta "
            "carpeta con la línea: GROQ_API_KEY=tu_key_aqui"
        )
    return ChatGroq(model=GROQ_MODEL, temperature=LLM_TEMPERATURE, api_key=api_key)


def formatear_contexto(documentos_recuperados):
    """
    Junta los fragmentos recuperados en un solo bloque de texto,
    etiquetando cada uno con su número de página de origen.
    """
    return "\n\n---\n\n".join(
        f"[Fragmento {i+1} — Pág. {doc.metadata.get('page', '?')}]\n{doc.page_content}"
        for i, doc in enumerate(documentos_recuperados)
    )


def obtener_paginas_citadas(documentos_recuperados):
    """
    Devuelve la lista ordenada y sin repetidos de páginas de donde
    salió el contexto usado, para citarlas al final de la respuesta.
    Sumamos 1 porque PyPDFLoader numera las páginas desde 0.
    """
    paginas = {doc.metadata.get("page", -1) for doc in documentos_recuperados}
    paginas_legibles = sorted(p + 1 for p in paginas if p != -1)
    return paginas_legibles


def responder_pregunta(pregunta: str, vector_store, llm, prompt_template, k: int = 5) -> dict:
    """
    Pipeline RAG completo para una sola pregunta:
    retrieval -> prompt aumentado -> generación -> cita de páginas.
    """
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k},
    )
    documentos_recuperados = retriever.invoke(pregunta)

    contexto = formatear_contexto(documentos_recuperados)
    prompt_aumentado = prompt_template.invoke({
        "nombre": ASISTENTE_NOMBRE,
        "rol": ASISTENTE_ROL,
        "contexto": contexto,
        "pregunta": pregunta,
    })

    respuesta = llm.invoke(prompt_aumentado)
    paginas = obtener_paginas_citadas(documentos_recuperados)

    return {
        "respuesta": respuesta.content,
        "paginas": paginas,
        "fragmentos": documentos_recuperados,
    }


def imprimir_bienvenida():
    print("=" * 64)
    print(f"  {ASISTENTE_NOMBRE} — {ASISTENTE_ROL}")
    print("=" * 64)
    print("Escribe tu pregunta sobre la NTC-ISO/IEC 27001:2013.")
    print("Escribe 'salir' para terminar la conversación.")
    print("-" * 64)


def main():
    print("Cargando base de conocimiento y modelo...")
    vector_store = cargar_vector_store()
    llm = construir_llm()
    prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

    imprimir_bienvenida()

    while True:
        pregunta = input("\nTú: ").strip()

        if not pregunta:
            continue
        if pregunta.lower() in {"salir", "exit", "quit"}:
            print(f"\n{ASISTENTE_NOMBRE}: ¡Hasta luego! 👋")
            break

        resultado = responder_pregunta(pregunta, vector_store, llm, prompt_template)

        print(f"\n{ASISTENTE_NOMBRE}: {resultado['respuesta']}")

        if resultado["paginas"]:
            paginas_str = ", ".join(str(p) for p in resultado["paginas"])
            print(f"\n📄 Fuente: NTC-ISO/IEC 27001:2013 — Página(s) {paginas_str}")


if __name__ == "__main__":
    main()
