"""
config.py
=========
Configuración centralizada del proyecto Sentinel.

Todos los demás scripts (1_cargar_pdf.py, 2_crear_chunks.py, etc.)
importan estas constantes para no repetir valores (rutas, modelo de
embeddings, nombre del asistente...) en cada archivo.
"""

import os

# ── Rutas del proyecto ──────────────────────────────────────────────
# os.path.dirname(__file__) = carpeta donde está este config.py.
# Así, sin importar desde dónde ejecutes los scripts, las rutas
# siempre apuntan al lugar correcto.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PDF_PATH = os.path.join(BASE_DIR, "NTC_ISO_IEC_27001_2013.pdf")
PERSIST_DIR = os.path.join(BASE_DIR, "chromadb_sentinel")
COLLECTION_NAME = "iso_27001"

# ── Parámetros de chunking ──────────────────────────────────────────
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# ── Modelo de embeddings (local, sin API key, sin límite de cuota) ──
EMBEDDING_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"

# ── Modelo LLM (Groq) ────────────────────────────────────────────────
GROQ_MODEL = "llama-3.3-70b-versatile"
LLM_TEMPERATURE = 0.2

# ── Identidad del asistente ─────────────────────────────────────────
ASISTENTE_NOMBRE = "Sentinel"
ASISTENTE_ROL = (
    "Asistente inteligente basado en la NTC-ISO/IEC 27001 para la "
    "gestión de seguridad de la información"
)

# Plantilla del prompt aumentado. {nombre} y {rol} se llenan con los
# valores de arriba; {contexto} y {pregunta} se llenan en tiempo de
# ejecución con lo que el usuario pregunte y lo que se recupere de
# la base vectorial.
PROMPT_TEMPLATE = """Eres {nombre}, {rol}.

Tu única fuente de verdad es el contexto que se te entrega abajo, extraído
directamente de la norma NTC-ISO/IEC 27001:2013. Sigue estas reglas sin
excepción:

1. Responde ÚNICAMENTE con información presente en el contexto.
2. Si la respuesta no está en el contexto, responde exactamente:
   "No encuentro esa información en la NTC-ISO/IEC 27001. ¿Quieres que
   busque algo relacionado dentro de la norma?"
3. Nunca inventes artículos, numerales o controles que no aparezcan en el
   contexto.
4. Sé claro, profesional y directo, como corresponde a un asistente de
   cumplimiento normativo.

Contexto recuperado de la norma:
{contexto}

Pregunta del usuario:
{pregunta}

Respuesta:"""
