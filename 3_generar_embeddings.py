"""
3_generar_embeddings.py
=======================
PASO 3 del pipeline RAG: Generación de embeddings.

Qué hace:
---------
Convierte cada chunk de texto en un vector de números (embedding), que
representa su SIGNIFICADO en un espacio matemático. Dos textos con
significado parecido tendrán vectores "cercanos", aunque no compartan
ninguna palabra exacta.

A DIFERENCIA de GoogleGenerativeAIEmbeddings (Gemini), aquí usamos HuggingFaceEmbeddings con el modelo
"paraphrase-multilingual-MiniLM-L12-v2". Esto corre LOCALMENTE en tu
computadora (CPU), así que:

  - No necesita API key.
  - No tiene límite de cuota ni de tokens por minuto.
  - No depende de tener internet una vez descargado el modelo
    (~120 MB, se descarga automáticamente la primera vez que lo usas).

Esto resuelve directamente el error de "cuota agotada" con
la API de Gemini, porque el cálculo de los embeddings ya no pasa por
ningún servidor externo.
"""

from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL
from importlib import import_module

cargar_pdf = import_module("1_cargar_pdf").cargar_pdf
crear_chunks = import_module("2_crear_chunks").crear_chunks


def obtener_modelo_embeddings():
    """
    Crea y devuelve el objeto de embeddings locales.

    Esta función se reutiliza en TODOS los demás scripts que necesiten
    convertir texto a vectores (guardar en ChromaDB, hacer una
    consulta, etc.), para asegurarnos de que siempre usamos exactamente
    el mismo modelo — si usaras modelos distintos para guardar y para
    consultar, los vectores no serían comparables entre sí.
    """
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


if __name__ == "__main__":
    documentos = cargar_pdf()
    chunks = crear_chunks(documentos)

    print(f"[OK] Cargando modelo de embeddings: {EMBEDDING_MODEL}")
    print("(la primera vez puede tardar un poco mientras se descarga)")
    embeddings_model = obtener_modelo_embeddings()
    print("[OK] Modelo de embeddings listo (corre en CPU, sin API key)")
    print()

    texto_ejemplo = chunks[10].page_content
    vector_ejemplo = embeddings_model.embed_query(texto_ejemplo)

    print("Texto de muestra:")
    print(f"  {texto_ejemplo[:150]}...")
    print()
    print("Embedding generado:")
    print(f"  Dimensiones del vector: {len(vector_ejemplo)}")
    print(f"  Primeros 8 valores:     {[round(v, 4) for v in vector_ejemplo[:8]]}")
