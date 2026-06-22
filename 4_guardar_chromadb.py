"""
4_guardar_chromadb.py
======================
PASO 4 del pipeline RAG: Almacenamiento en base de datos vectorial.

Qué hace:
---------
Toma todos los chunks, los convierte en embeddings, y los guarda en
ChromaDB — una base de datos especializada en buscar por similitud
entre vectores (no por igualdad exacta, como una base SQL normal).

Este script solo se debe correr UNA VEZ por documento (o cada vez que
el documento cambie). Una vez que la base ya existe en disco, los
demás scripts (5_chat_rag.py) simplemente la ABREN, sin recalcular
nada.
"""

import os
import shutil
from langchain_chroma import Chroma
from config import PERSIST_DIR, COLLECTION_NAME
from importlib import import_module

cargar_pdf = import_module("1_cargar_pdf").cargar_pdf
crear_chunks = import_module("2_crear_chunks").crear_chunks
obtener_modelo_embeddings = import_module("3_generar_embeddings").obtener_modelo_embeddings


def construir_base_vectorial(forzar_recreacion: bool = False):
    """
    Construye (o reutiliza) la base vectorial ChromaDB.

    Si forzar_recreacion=True, borra la base anterior y la reconstruye
    desde cero. Si es False y la base ya existe, simplemente la abre
    sin volver a procesar el PDF (ahorra tiempo y cómputo).
    """
    embeddings_model = obtener_modelo_embeddings()

    base_existente = os.path.isdir(PERSIST_DIR) and os.listdir(PERSIST_DIR)

    if base_existente and not forzar_recreacion:
        print(f"[OK] Base vectorial existente encontrada en {PERSIST_DIR}/")
        print("     Se reutiliza sin volver a procesar el PDF.")
        vector_store = Chroma(
            persist_directory=PERSIST_DIR,
            embedding_function=embeddings_model,
            collection_name=COLLECTION_NAME,
        )
        return vector_store

    if base_existente and forzar_recreacion:
        shutil.rmtree(PERSIST_DIR)
        print(f"Base anterior eliminada: {PERSIST_DIR}/")

    print("Cargando y dividiendo el PDF en chunks...")
    documentos = cargar_pdf()
    chunks = crear_chunks(documentos)
    print(f"  {len(chunks)} chunks listos para indexar")

    print("Generando embeddings y guardando en ChromaDB (esto toma uno o dos minutos)...")
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings_model,
        persist_directory=PERSIST_DIR,
        collection_name=COLLECTION_NAME,
        collection_metadata={"hnsw:space": "cosine"},
    )

    return vector_store


if __name__ == "__main__":
    vector_store = construir_base_vectorial(forzar_recreacion=True)
    total = vector_store._collection.count()

    print()
    print("[OK] Base vectorial lista")
    print(f"  Ubicación:            {PERSIST_DIR}/")
    print(f"  Colección:            {COLLECTION_NAME}")
    print(f"  Fragmentos indexados: {total}")
