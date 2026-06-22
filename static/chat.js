/**
 * chat.js
 * =======
 * Lógica del lado del cliente para el chat de Sentinel.
 *
 * Flujo:
 *   1. El usuario escribe una pregunta y la envía.
 *   2. Se pinta su mensaje en la conversación.
 *   3. Se muestra un indicador "pensando" (clonado de #tpl-thinking).
 *   4. Se hace POST a /preguntar con la pregunta.
 *   5. Se reemplaza el indicador con la respuesta real de Sentinel,
 *      incluyendo los chips de páginas citadas si las hay.
 */

const form = document.getElementById("form-chat");
const input = document.getElementById("input-pregunta");
const btnEnviar = document.getElementById("btn-enviar");
const conversation = document.getElementById("conversation");

const tplUser = document.getElementById("tpl-user");
const tplBot = document.getElementById("tpl-bot");
const tplThinking = document.getElementById("tpl-thinking");

function scrollToEnd() {
  conversation.scrollTo({ top: conversation.scrollHeight, behavior: "smooth" });
}

function pintarMensajeUsuario(texto) {
  const nodo = tplUser.content.cloneNode(true);
  nodo.querySelector(".msg__bubble").textContent = texto;
  conversation.appendChild(nodo);
  scrollToEnd();
}

function pintarPensando() {
  const nodo = tplThinking.content.cloneNode(true);
  const elemento = nodo.querySelector(".msg--thinking");
  conversation.appendChild(nodo);
  scrollToEnd();
  return conversation.lastElementChild;
}

function pintarRespuestaSentinel(texto, paginas) {
  const nodo = tplBot.content.cloneNode(true);
  nodo.querySelector(".msg__text").textContent = texto;

  if (paginas && paginas.length > 0) {
    const evidence = nodo.querySelector(".evidence");
    const chipsBox = nodo.querySelector(".evidence__chips");
    evidence.hidden = false;
    paginas.forEach((pagina) => {
      const chip = document.createElement("span");
      chip.className = "evidence-chip";
      chip.textContent = `Pág. ${pagina}`;
      chipsBox.appendChild(chip);
    });
  }

  conversation.appendChild(nodo);
  scrollToEnd();
}

function pintarError(mensaje) {
  const nodo = tplBot.content.cloneNode(true);
  nodo.querySelector(".msg__text").textContent = mensaje;
  conversation.appendChild(nodo);
  scrollToEnd();
}

async function enviarPregunta(pregunta) {
  const respuestaHTTP = await fetch("/preguntar", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ pregunta }),
  });

  if (!respuestaHTTP.ok) {
    throw new Error("No se pudo obtener respuesta del servidor.");
  }

  return respuestaHTTP.json();
}

form.addEventListener("submit", async (evento) => {
  evento.preventDefault();

  const pregunta = input.value.trim();
  if (!pregunta) return;

  pintarMensajeUsuario(pregunta);
  input.value = "";
  input.focus();
  btnEnviar.disabled = true;

  const nodoPensando = pintarPensando();

  try {
    const data = await enviarPregunta(pregunta);
    nodoPensando.remove();

    if (data.error) {
      pintarError(`No fue posible procesar la consulta: ${data.error}`);
    } else {
      pintarRespuestaSentinel(data.respuesta, data.paginas);
    }
  } catch (err) {
    nodoPensando.remove();
    pintarError(
      "No fue posible contactar al servidor. Verifique que la aplicación Flask esté en ejecución."
    );
  } finally {
    btnEnviar.disabled = false;
  }
});
