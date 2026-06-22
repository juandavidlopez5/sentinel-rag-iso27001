# Sentinel — Asistente RAG sobre NTC-ISO/IEC 27001:2013

## 1. Información del estudiante

- **Estudiante:** Juan David López Camargo
- **Fecha:** 21 de junio de 2026

## 2. Documento seleccionado y justificación

**Documento:** NTC-ISO/IEC 27001:2013 — *Tecnología de la información.
Técnicas de seguridad. Sistemas de gestión de la seguridad de la
información. Requisitos.* (Norma técnica colombiana, adopción idéntica
de la ISO/IEC 27001:2013, editada por ICONTEC).

**Justificación:** se eligió este documento por tres razones:

1. **Relevancia temática:** es una norma de referencia mundial en
   gestión de seguridad de la información, con aplicación directa al
   área de especialización en ciencia de datos y a un interés personal
   en ciberseguridad.
2. **Estructura propicia para RAG:** el documento está organizado en
   numerales y controles claramente enumerados (numerales 4 a 10, y el
   Anexo A con 114 controles agrupados por dominio), lo que facilita
   una recuperación de contexto precisa y una citación exacta por
   página.
3. **Utilidad práctica real:** a diferencia de un documento puramente
   teórico, esta norma se consulta constantemente en el mundo laboral
   (auditorías, certificaciones, definición de políticas), por lo que
   un asistente conversacional sobre su contenido tiene un caso de uso
   genuino más allá del ejercicio académico.

## 3. Persona usuaria objetivo y caso de uso

**Persona usuaria objetivo:** cualquier persona dentro de una
organización —desde un empleado sin formación técnica en seguridad
hasta un encargado de TI o el dueño de una pequeña empresa— que
necesita resolver una duda concreta sobre buenas prácticas de
seguridad de la información, sin tener que leer ni interpretar el
documento normativo completo.

**Caso de uso:** Sentinel actúa como un punto de consulta rápido y
trazable. En lugar de buscar manualmente en 26 páginas de controles
técnicos, el usuario formula su duda en lenguaje natural y cotidiano
("perdí mi contraseña", "soy dueño de una pequeña empresa") y Sentinel:

1. Traduce esa necesidad práctica a los controles formales de la norma
   que aplican.
2. Responde basándose únicamente en el contenido real del documento.
3. Cita las páginas exactas consultadas, para que la respuesta sea
   verificable y no quede como una afirmación sin respaldo.

Esto es especialmente valioso para personas sin trasfondo en
normativas de seguridad, que necesitan una respuesta práctica y
orientadora sin perder la trazabilidad hacia la fuente oficial.

## 4. Preguntas y respuestas generadas por el sistema

### Pregunta 1
**Hola Sentinel, perdí mi contraseña y quiero crear una nueva, ¿qué recomendaciones de seguridad debería seguir?**

> Según el contexto proporcionado, específicamente en el fragmento 2, se
> menciona el control A.9.4.3 "Sistema de gestión de contraseñas", que
> establece que "Los sistemas de gestión de contraseña deben ser
> interactivos y deben asegurar la calidad de las contraseñas". Por lo
> tanto, te recomiendo que al crear una nueva contraseña, sigas las
> recomendaciones de seguridad de calidad de contraseñas que establezca
> el sistema de gestión de contraseñas de tu organización. Esto puede
> incluir requisitos como longitud mínima, combinación de caracteres
> (letras, números, símbolos), evitar contraseñas comunes o fácilmente
> adivinables, entre otros.

**Evidencia:** Pág. 24, Pág. 26, Pág. 27, Pág. 31

---

### Pregunta 2
**¿Qué debe hacer una organización cuando ocurre un incidente de seguridad de la información?**

> Según el fragmento 4, específicamente en el control A.16.1.1, se deben
> establecer las responsabilidades y procedimientos de gestión para
> asegurar una respuesta rápida, eficaz y ordenada a los incidentes de
> seguridad de la información. Además, el objetivo del control A.16.1
> es asegurar un enfoque coherente y eficaz para la gestión de
> incidentes de seguridad de la información, incluida la comunicación
> sobre eventos de seguridad y debilidades. Por lo tanto, cuando ocurre
> un incidente de seguridad de la información, la organización debe
> seguir los procedimientos y responsabilidades establecidos para
> gestionar el incidente de manera rápida, eficaz y ordenada.

**Evidencia:** Pág. 8, Pág. 12, Pág. 13, Pág. 16, Pág. 29

---

### Pregunta 3
**¿Cómo debería una empresa controlar las contraseñas y accesos de sus empleados?**

> Según el contexto proporcionado, una empresa debería controlar las
> contraseñas y accesos de sus empleados de la siguiente manera:
> - Revisar los derechos de acceso de los usuarios a intervalos
>   regulares (A.9.2.5).
> - Retirar o ajustar los derechos de acceso de los empleados y usuarios
>   externos cuando termine su empleo, contrato o acuerdo, o cuando se
>   hagan cambios (A.9.2.6).
> - Exigir a los usuarios que cumplan las prácticas de la organización
>   para el uso de información de autenticación secreta (A.9.3.1).
> - Restringir el acceso a la información según los requisitos de
>   negocio, la clasificación de la información y los riesgos
>   percibidos (A.7.1.1, aunque no se encuentra en el fragmento
>   relacionado con el control de acceso, es relevante para la gestión
>   de accesos).
> - Establecer acuerdos contractuales que definan las responsabilidades
>   de los empleados y contratistas en cuanto a la seguridad de la
>   información (A.7.1.2).
>
> Además, la dirección debe exigir a todos los empleados y contratistas
> la aplicación de la seguridad de la información de acuerdo con las
> políticas y procedimientos establecidos por la organización (A.7.2.1),
> y proporcionar toma de conciencia, educación y formación en la
> seguridad de la información (A.7.2.2).

**Evidencia:** Pág. 15, Pág. 21, Pág. 23, Pág. 26

---

### Pregunta 4
**Soy dueño de una pequeña empresa, ¿qué puedo hacer para proteger la información de mis clientes?**

> Para proteger la información de tus clientes, debes considerar varios
> controles establecidos en la norma NTC-ISO/IEC 27001. En primer
> lugar, es importante establecer una política de seguridad de la
> información (A.15.1.1) que incluya requisitos para mitigar los
> riesgos asociados con el acceso a los activos de la organización,
> incluyendo la información de los clientes. Además, debes asegurarte
> de que los acuerdos con proveedores (A.15.1.2) incluyan requisitos de
> seguridad de la información pertinentes para proteger la información
> de tus clientes. Esto es especialmente importante si tus proveedores
> tienen acceso a la información de tus clientes. También es
> fundamental proteger la información de registro (A.12.4.2) y los
> registros del administrador y del operador del sistema (A.12.4.3)
> para evitar alteraciones y accesos no autorizados. Asimismo, debes
> considerar la protección de la información en las transacciones de
> los servicios de las aplicaciones (A.14.1.3) y la protección de la
> información involucrada en los servicios de las aplicaciones que
> pasan sobre redes públicas (A.13.1.1, aunque este control no está
> explícitamente mencionado en el contexto proporcionado, A.14.1.1 sí
> lo hace). Finalmente, es importante asegurarte de que la privacidad y
> la protección de la información de datos personales (A.18.1.4) estén
> aseguradas, según lo exige la legislación y la reglamentación
> pertinentes. Recuerda que la protección de la información de tus
> clientes es un proceso continuo que requiere la implementación y el
> seguimiento de controles y procedimientos adecuados.

**Evidencia:** Pág. 12, Pág. 26, Pág. 28, Pág. 29, Pág. 31

---

### Pregunta 5
**¿Cómo puedo evitar que personas no autorizadas accedan a mis archivos?**

> Para evitar que personas no autorizadas accedan a tus archivos, se
> deben implementar controles de acceso. Según el control A.9.4.1, "El
> acceso a la información y a las funciones de los sistemas de las
> aplicaciones se debe restringir de acuerdo con la política de control
> de acceso". Además, el control A.9.2.5 establece que "Los propietarios
> de los activos deben revisar los derechos de acceso de los usuarios,
> a intervalos regulares", lo que puede ayudar a identificar y corregir
> accesos no autorizados. También es importante mencionar el control
> A.9.2.6, que establece que "Los derechos de acceso de todos los
> empleados y de usuarios externos a la información y a las
> instalaciones de procesamiento de información se deben retirar al
> terminar su empleo, contrato o acuerdo, o se deben ajustar cuando se
> hagan cambios". Estas medidas pueden ayudar a prevenir el acceso no
> autorizado a tus archivos.

**Evidencia:** Pág. 23, Pág. 28, Pág. 31

## 5. Instrucciones para ejecutar el sistema

### Requisitos previos

- Python 3.10 o superior
- Una API key gratuita de Groq (ver paso 3)

### Paso 1 — Instalar dependencias

```bash
pip install -r requirements.txt
```
### Paso 2 — Crea y activa un entorno virtual.

1. Abre un terminal en VSC y crea un entorno virtual.
   ```bash
   py -m venv .venv
   ```
2. Activa el entorno virtual.
   ```bash
   .\.venv\Scripts\activate 
   ```

### Paso 3 — Configurar la API key de Groq

1. Ve a [https://console.groq.com](https://console.groq.com) y crea una
   cuenta gratuita.
2. En **API Keys** → **Create API Key**, genera tu clave.
3. Pegala el archivo `.env` y pon tu clave API_Key:
   ```
   GROQ_API_KEY=xxxxxxxxxxxx
   ```

> Nota: los embeddings (paso de vectorización) corren localmente con
> Sentence Transformers y **no requieren ninguna API key** ni generan
> costos ni límites de cuota. Solo el modelo de generación de texto
> (LLM) usa la API de Groq.

### Paso 4 — Orden de ejecución

La primera vez que se usa el sistema, conviene correr los scripts en
orden para verificar cada paso del pipeline:

```bash
python 1_cargar_pdf.py          # Verifica que el PDF se carga bien
python 2_crear_chunks.py        # Verifica el chunking
python 3_generar_embeddings.py  # Descarga el modelo de embeddings (~120 MB, solo la primera vez)
python 4_guardar_chromadb.py    # Construye la base vectorial (tarda 1-2 min)
```

Una vez construida la base (carpeta `chromadb_sentinel/`), para usar
el asistente hay dos opciones:

**Opción A — Chat por consola:**
```bash
python 5_chat_rag.py
```

**Opción B — Interfaz web (recomendada):**
```bash
python app.py
```
Luego abrir `http://127.0.0.1:5000` en el navegador o la direccion IP que te haya generado.

> Si el documento fuente cambia o se quiere reconstruir la base desde
> cero, basta con volver a ejecutar `python 4_guardar_chromadb.py` —
> los demás scripts no necesitan volver a correrse.
