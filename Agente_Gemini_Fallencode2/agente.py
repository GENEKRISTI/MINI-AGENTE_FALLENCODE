
import os
import sys
import re
import requests

from pathlib import Path
from datetime import datetime
from getpass import getpass
from urllib.parse import urlparse
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from google import genai
from google.genai import types


# ============================================================
# CONFIGURACIÓN GENERAL
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

if not API_KEY:
    print("\nNo se encontró GEMINI_API_KEY.")
    API_KEY = getpass("Introduce tu API Key de Gemini: ").strip()

    if not API_KEY:
        print("No se proporcionó una API Key.")
        sys.exit(1)

cliente = genai.Client(api_key=API_KEY)

POOL_MODELOS = [
    "gemini-3.5-flash",
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash"
]

CATALOGO_MODELOS = [
    "gemini-3.5-flash",
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash",
    "gemini-4-hydrogen",
    "gemini-4-neon",
    "gemini-4-carbon",
    "gemini-4-argon",
    "gemini-decision-1"
]

modelo_actual = POOL_MODELOS[0]

historial = []
ultima_respuesta = ""
ultimo_codigo = ""

INSTRUCCIONES = """
Eres FALLENCODE, un agente de inteligencia artificial.

Tu función es conversar, razonar, ayudar con programación,
explicar temas, investigar y asistir al usuario.

Responde en español cuando el usuario escriba en español.
Sé claro, organizado y preciso.
Cuando escribas código, utiliza bloques de código.
No inventes resultados de búsquedas ni archivos.

Puedes utilizar herramientas para leer archivos locales,
guardar archivos y consultar información web cuando sea necesario.
Antes de modificar un archivo, asegúrate de comprender lo solicitado.
"""


# ============================================================
# COLORES Y DISEÑO
# ============================================================

MORADO = "\033[95m"
CELESTE = "\033[96m"
BLANCO = "\033[97m"
RESET = "\033[0m"


def mostrar_banner():
    linea = "═" * 78

    print()
    print(f"{MORADO}{linea}{RESET}")
    print(f"{MORADO}💜💜 AGENTE GEMINI FALLENCODE 💜💜{RESET}")
    print(f"{CELESTE}(LOCAL + WEB + POOL){RESET}")
    print(f"{CELESTE}Modelo activo: {modelo_actual}{RESET}")
    print(f"{BLANCO}{'─' * 78}{RESET}")

    print(
        f"{CELESTE}Comandos: /modelos | /limpiar | /guardar | "
        f"/notepad | script <archivo> | /salir{RESET}"
    )

    print(f"{MORADO}{linea}{RESET}")
    print()


# ============================================================
# HERRAMIENTAS LOCALES
# ============================================================

def resolver_ruta(ruta):
    """Convierte una ruta relativa en una ruta dentro del proyecto."""
    ruta = Path(ruta).expanduser()

    if not ruta.is_absolute():
        ruta = BASE_DIR / ruta

    return ruta.resolve()


def leer_local(ruta: str) -> str:
    """
    Lee archivos de texto o muestra el contenido de una carpeta.
    Máximo 10,000 caracteres o 80 elementos.
    """

    try:
        archivo = resolver_ruta(ruta)

        if not archivo.exists():
            return f"No existe la ruta: {archivo}"

        if archivo.is_dir():
            elementos = list(archivo.iterdir())[:80]

            if not elementos:
                return "La carpeta está vacía."

            return "\n".join(
                f"{'[CARPETA]' if elemento.is_dir() else '[ARCHIVO]'} "
                f"{elemento.name}"
                for elemento in elementos
            )

        extensiones = {
            ".txt", ".py", ".html", ".css", ".js",
            ".json", ".csv", ".md", ".xml", ".yaml",
            ".yml", ".bat", ".ps1", ".sql", ".ini",
            ".log", ".env"
        }

        if archivo.suffix.lower() not in extensiones:
            return "Tipo de archivo no permitido para lectura de texto."

        contenido = archivo.read_text(
            encoding="utf-8",
            errors="replace"
        )

        if len(contenido) > 10000:
            contenido = contenido[:10000]
            contenido += "\n\n[Contenido limitado a 10,000 caracteres]"

        return contenido

    except Exception as error:
        return f"Error al leer: {error}"


def guardar_local(ruta: str, contenido: str) -> str:
    """Crea o sobrescribe un archivo local."""

    try:
        archivo = resolver_ruta(ruta)

        archivo.parent.mkdir(parents=True, exist_ok=True)

        archivo.write_text(
            contenido,
            encoding="utf-8"
        )

        return f"Archivo guardado correctamente: {archivo}"

    except Exception as error:
        return f"Error al guardar: {error}"


# ============================================================
# HERRAMIENTA WEB
# ============================================================

def ver_web_o_buscar(url_o_consulta: str) -> str:
    """
    Si recibe una URL, descarga y limpia su contenido HTML.
    Si recibe una consulta, utiliza DuckDuckGo Instant Answer.
    """

    entrada = url_o_consulta.strip()

    if not entrada:
        return "No se proporcionó una URL ni una consulta."

    try:
        analizada = urlparse(entrada)

        if analizada.scheme in ("http", "https") and analizada.netloc:

            respuesta = requests.get(
                entrada,
                timeout=15,
                headers={
                    "User-Agent": "Mozilla/5.0 FALLENCODE"
                }
            )

            respuesta.raise_for_status()

            sopa = BeautifulSoup(
                respuesta.text,
                "html.parser"
            )

            for elemento in sopa(
                ["script", "style", "noscript", "header", "footer"]
            ):
                elemento.decompose()

            texto = sopa.get_text(
                separator="\n",
                strip=True
            )

            return texto[:10000] or "La página no contiene texto legible."

        url = "https://api.duckduckgo.com/"

        respuesta = requests.get(
            url,
            params={
                "q": entrada,
                "format": "json",
                "no_html": 1,
                "skip_disambig": 1
            },
            timeout=15
        )

        respuesta.raise_for_status()

        datos = respuesta.json()

        resultados = []

        if datos.get("AbstractText"):
            resultados.append(datos["AbstractText"])

        for tema in datos.get("RelatedTopics", []):
            if isinstance(tema, dict):
                if tema.get("Text"):
                    resultados.append(tema["Text"])

                for subtema in tema.get("Topics", []):
                    if isinstance(subtema, dict) and subtema.get("Text"):
                        resultados.append(subtema["Text"])

        if not resultados:
            return (
                "DuckDuckGo no proporcionó una respuesta directa. "
                "Intenta con otra consulta o proporciona una URL."
            )

        return "\n\n".join(resultados[:10])[:10000]

    except Exception as error:
        return f"Error al consultar la web: {error}"


# ============================================================
# CONVERSACIÓN CON GEMINI
# ============================================================

def es_error_transitorio(error):
    """Identifica errores que justifican cambiar de modelo."""

    mensaje = str(error).lower()

    indicadores = [
        "503",
        "429",
        "quota",
        "resource_exhausted",
        "service unavailable",
        "overloaded",
        "temporarily unavailable",
        "rate limit",
        "deadline exceeded",
        "timeout",
        "500",
        "502",
        "504"
    ]

    return any(indicador in mensaje for indicador in indicadores)



def conversar_con_gemini(mensaje):
    global historial
    global modelo_actual
    global ultima_respuesta

    contenido = historial + [mensaje]

    modelos_a_probar = [modelo_actual]

    for modelo in POOL_MODELOS:
        if modelo not in modelos_a_probar:
            modelos_a_probar.append(modelo)

    for modelo in modelos_a_probar:
        try:
            chat = cliente.chats.create(
                model=modelo,
                config=types.GenerateContentConfig(
                    system_instruction=INSTRUCCIONES,
                    tools=[
                        leer_local,
                        guardar_local,
                        ver_web_o_buscar
                    ],
                    temperature=0.7
                ),
                history=historial
            )


            respuesta = chat.send_message(mensaje)
            texto = respuesta.text

            if not texto:
                print("\nDIAGNÓSTICO DE GEMINI:")
                print(repr(respuesta))
                texto = "Gemini devolvió una respuesta vacía. Revisa el diagnóstico anterior."

            historial.append(
                types.Content(
                    role="user",
                    parts=[types.Part.from_text(text=mensaje)]
                )
            )

            historial.append(
                types.Content(
                    role="model",
                    parts=[types.Part.from_text(text=texto)]
                )
            )

            modelo_actual = modelo
            ultima_respuesta = texto

            return texto

        except Exception as error:
            print(f"\nError con {modelo}: {error}")

            if es_error_transitorio(error):
                continue

            return (
                "No se pudo completar la solicitud.\n"
                "Comprueba tu conexión, la API Key y el acceso al modelo.\n"
                f"Detalle: {error}"
            )

    return (
        "No fue posible obtener respuesta con los modelos disponibles. "
        "Puede existir un problema temporal o de cuota."
    )

# ============================================================
# MODELOS
# ============================================================

def mostrar_modelos():
    global modelo_actual
    global POOL_MODELOS

    print(f"\n{MORADO}========== MODELOS GEMINI =========={RESET}")

    for numero, modelo in enumerate(CATALOGO_MODELOS, start=1):

        estado = "  < ACTIVO" if modelo == modelo_actual else ""

        print(
            f"{CELESTE}{numero}. {modelo}{estado}{RESET}"
        )

    seleccion = input(
        "\nSelecciona un número o pulsa ENTER para conservar el actual: "
    ).strip()

    if not seleccion:
        print(f"{CELESTE}Se conserva: {modelo_actual}{RESET}")
        return

    if not seleccion.isdigit():
        print("Selección no válida.")
        return

    numero = int(seleccion)

    if numero < 1 or numero > len(CATALOGO_MODELOS):
        print("Número fuera del catálogo.")
        return

    modelo_elegido = CATALOGO_MODELOS[numero - 1]

    modelo_actual = modelo_elegido

    if modelo_elegido in POOL_MODELOS:
        POOL_MODELOS.remove(modelo_elegido)

    POOL_MODELOS.insert(0, modelo_elegido)

    print(
        f"\n{CELESTE}Modelo seleccionado: {modelo_actual}{RESET}"
    )


# ============================================================
# GUARDAR CONVERSACIONES
# ============================================================

def guardar_conversacion():
    if not historial:
        return "Todavía no hay una conversación para guardar."

    carpeta = BASE_DIR / "historial_chats"
    carpeta.mkdir(parents=True, exist_ok=True)

    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

    archivo = carpeta / f"conversacion_{fecha}.txt"

    lineas = [
        "CONVERSACIÓN FALLENCODE",
        f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}",
        f"Modelo: {modelo_actual}",
        "=" * 60,
        ""
    ]

    for mensaje in historial:

        autor = "Tú" if mensaje.role == "user" else "FALLENCODE"

        textos = []

        for parte in mensaje.parts or []:
            if getattr(parte, "text", None):
                textos.append(parte.text)

        if textos:
            lineas.append(f"{autor}:")
            lineas.append("\n".join(textos))
            lineas.append("\n" + "-" * 60 + "\n")

    archivo.write_text(
        "\n".join(lineas),
        encoding="utf-8"
    )

    return f"Conversación guardada en: {archivo}"


def abrir_notepad():
    import subprocess

    resultado = guardar_conversacion()

    if not historial:
        return resultado

    carpeta = BASE_DIR / "historial_chats"
    archivos = sorted(
        carpeta.glob("conversacion_*.txt"),
        key=lambda archivo: archivo.stat().st_mtime
    )

    if not archivos:
        return "No se encontró el archivo de conversación."

    try:
        os.startfile(str(archivos[-1]))
        return resultado + "\nAbriendo en el Bloc de notas."

    except Exception as error:
        return f"{resultado}\nNo se pudo abrir Notepad: {error}"


# ============================================================
# GUARDAR CÓDIGO GENERADO
# ============================================================

def guardar_ultimo_codigo(ruta):
    global ultimo_codigo

    if not ultimo_codigo:
        return "Todavía no hay código generado para guardar."

    return guardar_local(ruta, ultimo_codigo)


def extraer_codigo(texto):
    bloques = re.findall(
        r"```(?:[\w+#.-]+)?\s*\n(.*?)```",
        texto,
        re.DOTALL
    )

    if bloques:
        return bloques[-1].strip()

    return texto.strip()


# ============================================================
# COMANDOS
# ============================================================

def procesar_comando(entrada):
    global historial
    global ultimo_codigo
    global ultima_respuesta

    partes = entrada.split(maxsplit=1)

    comando = partes[0].lower()
    argumento = partes[1].strip() if len(partes) > 1 else ""

    if comando in ("/modelos", "modelos"):
        mostrar_modelos()
        return True

    elif comando in ("/limpiar", "limpiar", "cls", "clear"):

        historial.clear()
        ultima_respuesta = ""
        ultimo_codigo = ""

        os.system("cls")

        mostrar_banner()

        print(f"{CELESTE}Conversación limpiada.{RESET}")

        return True

    elif comando in ("/guardar", "guardar"):

        print(guardar_conversacion())
        return True

    elif comando in ("/notepad", "notepad", "bloc"):

        print(abrir_notepad())
        return True

    elif comando == "script":

        if not argumento:
            print("Uso: script nombre_archivo.py")
            return True

        codigo = extraer_codigo(ultima_respuesta)

        if not codigo:
            print("No hay código disponible.")
            return True

        print(guardar_local(argumento, codigo))
        return True

    elif comando in ("/salir", "salir", "exit", "quit"):

        print(f"\n{MORADO}Cerrando FALLENCODE. ¡Hasta pronto! 💜{RESET}")
        return False

    return None


# ============================================================
# INICIO DEL AGENTE
# ============================================================

def iniciar_agente():
    global ultima_respuesta
    global ultimo_codigo

    mostrar_banner()

    while True:

        try:
            entrada = input(
                f"{MORADO}Tú > {RESET}"
            ).strip()

            if not entrada:
                continue

            resultado = procesar_comando(entrada)

            if resultado is False:
                break

            if resultado is True:
                continue

            print(f"\n{CELESTE}FALLENCODE > {RESET}", end="")

            respuesta = conversar_con_gemini(entrada)

            print(respuesta)

            ultima_respuesta = respuesta
            ultimo_codigo = extraer_codigo(respuesta)

            print()

        except KeyboardInterrupt:
            print(
                f"\n{MORADO}Sesión interrumpida. "
                f"Escribe /salir para cerrar.{RESET}"
            )

        except Exception as error:
            print(f"\nError inesperado: {error}")


# ============================================================
# EJECUCIÓN
# ============================================================

if __name__ == "__main__":
    iniciar_agente()
