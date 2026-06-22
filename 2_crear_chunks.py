"""
2_crear_chunks.py
=================
PASO 2 del pipeline RAG: Creación de chunks.

Qué hace:
---------
Toma las páginas cargadas en el paso 1 y las divide en fragmentos más
pequeños (chunks). Esto es necesario porque:

  1. Los modelos de embeddings tienen un límite de cuánto texto pueden
     procesar de una sola vez.
  2. Fragmentos pequeños permiten recuperar SOLO la parte relevante de
     la norma para cada pregunta, en vez de páginas completas que
     mezclan temas distintos.

Usamos RecursiveCharacterTextSplitter, que intenta cortar primero por
párrafos ("\\n\\n"), luego por líneas ("\\n"), luego por espacios, y solo
como último recurso corta a mitad de palabra. Esto evita partir ideas
por la mitad siempre que sea posible.

El "chunk_overlap" (solapamiento) hace que el final de un chunk se
repita al inicio del siguiente, para no perder contexto justo en la
frontera entre dos fragmentos.
"""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP
from importlib import import_module

# Reutilizamos la función del script 1 en vez de copiar el código.
cargar_pdf = import_module("1_cargar_pdf").cargar_pdf


def crear_chunks(documentos):
    """Divide la lista de Document (páginas) en fragmentos más pequeños."""
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n", " ", ""],
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    chunks = text_splitter.split_documents(documentos)
    return chunks


if __name__ == "__main__":
    documentos = cargar_pdf()
    chunks = crear_chunks(documentos)

    print(f"Páginas originales:   {len(documentos)}")
    print(f"Chunks generados:     {len(chunks)}")
    print(f"Factor de expansión:  {len(chunks) / len(documentos):.1f}x")
    print()

    # Mostramos un chunk de ejemplo, con su página de origen, para que
    # quede claro que cada fragmento "recuerda" de dónde vino.
    ejemplo = chunks[10]
    print("Ejemplo — Chunk #10:")
    print(f"  Página de origen: {ejemplo.metadata.get('page', '?')}")
    print(f"  Longitud:         {len(ejemplo.page_content)} caracteres")
    print(f"  Contenido:")
    print("  " + "-" * 56)
    print(ejemplo.page_content)
