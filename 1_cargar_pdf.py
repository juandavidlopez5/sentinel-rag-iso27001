"""
1_cargar_pdf.py
===============
PASO 1 del pipeline RAG: Carga de documento.

Qué hace:
---------
Lee el PDF de la norma NTC-ISO/IEC 27001 y lo convierte en una lista de
objetos `Document` de LangChain — uno por cada página del PDF. Cada
Document tiene:
  - page_content: el texto de esa página
  - metadata: información de esa página, incluyendo el número de
    página (clave "page"), que usaremos más adelante para CITAR de
    dónde viene cada respuesta.

Este script es solo de comprobación: carga el PDF y muestra un resumen,
para confirmar que todo está en orden antes de pasar al chunking.
"""

from langchain_community.document_loaders import PyPDFLoader
from config import PDF_PATH


def cargar_pdf():
    """Carga el PDF y devuelve la lista de Document (uno por página)."""
    loader = PyPDFLoader(file_path=PDF_PATH)
    documentos = loader.load()
    return documentos


if __name__ == "__main__":
    documentos = cargar_pdf()

    print(f"[OK] PDF cargado: {PDF_PATH}")
    print(f"Total de páginas cargadas: {len(documentos)}")
    print()
    print("Vista previa de la primera página:")
    print("-" * 60)
    print(documentos[0].page_content[:400])
    print("-" * 60)
    print()
    print("Metadatos de la primera página:")
    for k, v in documentos[0].metadata.items():
        print(f"  {k}: {v}")
