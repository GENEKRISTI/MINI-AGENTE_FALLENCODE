from datetime import datetime
import html
import time
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote_plus
import urllib.request

from dotenv import load_dotenv
from google import genai
from google.genai import types


MODELO_POR_DEFECTO = "gemini-3.6-flash"


POOL_AUTO_INICIAL = [
    "gemini-3.8-flash",
    "gemini-3.6-flash"
]

CATALOGO_COMPLETO = [
    "gemini-3.5-flash",
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash",
    "gemini-4-hydrogen",
    "gemini-4-neon",
    "gemini-4-carbon",
    "gemini-4-argon",
    "gemini-decision-1",
]


def obtener_api_key() -> str:
    load_dotenv(override=True)
    key = os.environ.get("GEMINI_API_KEY", "").strip()
    print("API cargada correctamente:", bool(key))

    if not key:
        key = input("Pega tu GEMINI_API_KEY: ").strip()

    if not key:
        print("Error: falta la GEMINI_API_KEY.")
        sys.exit(1)

    return key


MORADO = "\033[95m"
AZUL = "\033[94m"
CIAN = "\033[96m"
BLANCO = "\033[97m"
RESET = "\033[0m"


def mostrar_banner(modelo_actual: str) -> None:
    os.system("cls" if os.name == "nt" else "clear")
    print(f"{MORADO}{'=' * 70}{RESET}")
    print(f"{MORADO} 💜💜 AGENTE GEMINI FALLENCODE 💜💜(LOCAL + WEB + POOL ){RESET}")
    print(f"{AZUL}  Modelo activo: {modelo_actual}{RESET}")
    print("-" * 70)
    print(f"{AZUL}  Comandos: /modelos | limpiar | guardar | notepad | script <archivo> | salir{RESET}")
    print(f"{MORADO}{'=' * 70}{RESET}")


def seleccionar_modelo_interactivo(
    modelo_actual: str, pool_activo: list[str]
) -> str:
    print("\n" + "-" * 60)
    print("MODELOS DISPONIBLES")
    print("-" * 60)

    for i, modelo in enumerate(CATALOGO_COMPLETO, start=1):
        marca_actual = " [ACTIVO]" if modelo == modelo_actual else ""
        marca_pool = (
            " (en auto-pool)"
            if modelo in pool_activo
            else " (manual)"
        )
        print(f"{i}. {modelo}{marca_actual}{marca_pool}")

    seleccion = input("\nElige número o nombre y presiona ENTER: ").strip()

    if not seleccion:
        return modelo_actual

    elegido = None

    if seleccion.isdigit():
        indice = int(seleccion) - 1

        if 0 <= indice < len(CATALOGO_COMPLETO):
            elegido = CATALOGO_COMPLETO[indice]

    elif seleccion in CATALOGO_COMPLETO:
        elegido = seleccion

    if not elegido:
        print("Selección inválida.")
        return modelo_actual

    if elegido not in pool_activo:
        pool_activo.insert(0, elegido)

    print(f"Modelo cambiado a: {elegido}")

    return elegido


def leer_local(ruta: str) -> str:
    print(f"[Herramienta leer_local: {ruta}]")

    ruta_limpia = ruta.strip().strip('"').strip("'")
    ruta_path = Path(ruta_limpia).expanduser()

    if not ruta_path.exists():
        return f"No existe la ruta: {ruta_path}"

    if ruta_path.is_dir():
        elementos = [
            f"{'[DIR] ' if elemento.is_dir() else '[FILE] '}{elemento.name}"
            for elemento in sorted(ruta_path.iterdir())[:80]
        ]

        return f"Carpeta {ruta_path}:\n" + "\n".join(elementos)

    try:
        texto = ruta_path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        return texto[:10000]

    except Exception as error:
        return f"Error leyendo archivo: {error}"


def guardar_local(ruta: str, contenido: str) -> str:
    print(f"[Herramienta guardar_local: {ruta}]")

    ruta_limpia = ruta.strip().strip('"').strip("'")
    destino = Path(ruta_limpia).expanduser()

    try:
        destino.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        destino.write_text(
            contenido,
            encoding="utf-8"
        )

        return f"Archivo guardado en: {destino.resolve()}"

    except Exception as error:
        return f"Error guardando archivo: {error}"


def ver_web_o_buscar(url_o_consulta: str) -> str:
    print(f"[Herramienta web: {url_o_consulta}]")

    objetivo = url_o_consulta.strip()
    encabezados = {"User-Agent": "Mozilla/5.0"}

    try:
        if objetivo.startswith(("http://", "https://")):
            solicitud = urllib.request.Request(
                objetivo,
                headers=encabezados
            )

            with urllib.request.urlopen(
                solicitud, timeout=15
            ) as respuesta:
                pagina = respuesta.read().decode(
                    "utf-8", errors="replace"
                )

            pagina = re.sub(
                r"<script.*?</script>|<style.*?</style>",
                " ", pagina, flags=re.S | re.I
            )
            pagina = re.sub(r"<[^>]+>", " ", pagina)
            pagina = html.unescape(
                re.sub(r"\s+", " ", pagina)
            ).strip()

            return pagina[:8000]

        url = (
            "https://html.duckduckgo.com/html/?q="
            + quote_plus(objetivo)
        )

        solicitud = urllib.request.Request(
            url, headers=encabezados
        )

        with urllib.request.urlopen(
            solicitud, timeout=15
        ) as respuesta:
            pagina = respuesta.read().decode(
                "utf-8", errors="replace"
            )

        resultados = re.findall(
            r'<a[^>]*class="result__a"[^>]*href="([^"]+)"'
            r'[^>]*>(.*?)</a>',
            pagina,
            flags=re.S | re.I
        )

        if not resultados:
            return "No se encontraron resultados. Intenta otra búsqueda."

        lineas = []

        for enlace, titulo in resultados[:8]:
            titulo = html.unescape(
                re.sub(r"<[^>]+>", "", titulo)
            ).strip()

            lineas.append(f"- {titulo}\n  Enlace: {enlace}")

        return "\n".join(lineas)

    except Exception as error:
        return f"Error en consulta web: {error}"




def enviar_con_pool(
    cliente: genai.Client,
    historial: list[types.Content],
    pool_activo: list[str],
    modelo_actual: str
) -> tuple[str, str]:

    orden = pool_activo.copy()

    if modelo_actual not in orden:
        orden.append(modelo_actual)

    for modelo in orden:
        for intento in range(3):
            try:
                configuracion = types.GenerateContentConfig(
                    system_instruction=(
                        "Eres un asistente de consola en español. "
                        "Responde de forma clara y práctica. "
                        "Utiliza las herramientas cuando el usuario "
                        "solicite leer archivos, guardar información "
                        "o consultar la web."
                    ),
                    tools=[
                        leer_local,
                        guardar_local,
                        ver_web_o_buscar
                    ]
                )

                chat = cliente.chats.create(
                    model=modelo,
                    history=historial[:-1],
                    config=configuracion
                )

                respuesta = chat.send_message(
                    historial[-1].parts[0].text
                )

                return (
                    respuesta.text or "(Sin respuesta de texto)",
                    modelo
                )

            except Exception as error:
                mensaje = str(error)

                error_temporal = any(
                    codigo in mensaje
                    for codigo in ("503", "500", "502", "504")
                )

                print(
                    f"[Aviso] Modelo {modelo}, "
                    f"intento {intento + 1}: {mensaje}"
                )

                if error_temporal and intento < 2:
                    espera = 2 ** (intento + 1)
                    print(
                        f"[Reintento] Esperando {espera} segundos..."
                    )
                    time.sleep(espera)
                    continue

                break

    return (
        "No fue posible obtener respuesta de los modelos "
        "disponibles. Inténtalo más tarde.",
        modelo_actual
    )








def exportar_conversacion(
    registro_texto: list[str],
    abrir_notepad: bool = False
) -> None:

    if not registro_texto:
        print("[Aviso] No hay mensajes para guardar.")
        return

    carpeta = Path("historial_chats")
    carpeta.mkdir(exist_ok=True)

    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    archivo = carpeta / f"sesion_{marca_tiempo}.txt"

    archivo.write_text(
        "\n\n".join(registro_texto),
        encoding="utf-8"
    )

    print(f"Conversación guardada en: {archivo.resolve()}")

    if abrir_notepad and os.name == "nt":
        subprocess.Popen([
            "notepad.exe",
            str(archivo.resolve())
        ])

def guardar_ultimo_script(
    ultimo_texto_ia: str,
    nombre_archivo: str
) -> None:

    if not ultimo_texto_ia:
        print("[Aviso] Todavía no hay respuestas para guardar.")
        return

    bloques = re.findall(
        r"```[a-zA-Z0-9_+-]*\s*\n(.*?)```",
        ultimo_texto_ia,
        flags=re.S
    )

    contenido = (
        bloques[-1].strip()
        if bloques
        else ultimo_texto_ia.strip()
    )

    destino = Path(
        nombre_archivo.strip().strip('"').strip("'")
    )

    destino.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    destino.write_text(
        contenido,
        encoding="utf-8"
    )

    print(f"Archivo guardado en: {destino.resolve()}")


def main() -> None:

    if os.name == "nt":
        os.system("title 💜💙Agente Gemini FALLENCODE 💜💙")

    api_key = obtener_api_key()

    cliente = genai.Client(
        api_key=api_key
    )

    pool_activo = list(POOL_AUTO_INICIAL)
    modelo_actual = MODELO_POR_DEFECTO

    historial: list[types.Content] = []
    registro_texto: list[str] = []

    ultimo_texto_ia = ""

    mostrar_banner(modelo_actual)

    while True:

        try:

            mensaje = input(f"\n{MORADO}Tú > {RESET}").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nSaliendo...")
            break

        if not mensaje:
            continue

        comando = mensaje.lower().lstrip("/")

        if comando in {"salir", "exit", "quit"}:
            print("Cerrando el agente...")
            break

        if comando in {"modelos", "modelo"}:
            modelo_actual = seleccionar_modelo_interactivo(
                modelo_actual, pool_activo
            )
            mostrar_banner(modelo_actual)
            continue

        if comando == "limpiar":
            historial.clear()
            registro_texto.clear()
            ultimo_texto_ia = ""
            mostrar_banner(modelo_actual)
            print("Historial de conversación limpiado.")
            continue

        if comando == "guardar":
            exportar_conversacion(registro_texto, abrir_notepad=False)
            continue

        if comando == "notepad":
            exportar_conversacion(registro_texto, abrir_notepad=True)
            continue

          
        if comando.startswith("crear "):
            partes = mensaje.split(maxsplit=1)
            nombre = partes[1].strip().strip('"')

            contenido = input("Escribe el contenido del archivo: ")

            resultado = guardar_local(nombre, contenido)
            print(resultado)
            continue

        if comando.startswith("leer "):
            partes = mensaje.split(maxsplit=1)
            ruta = partes[1].strip().strip('"')

            print(leer_local(ruta))
            continue

        if comando.startswith("buscar "):
            partes = mensaje.split(maxsplit=1)
            consulta = partes[1]

            print(ver_web_o_buscar(consulta))
            continue


        if comando.startswith("script"):
            partes = mensaje.split(maxsplit=1)
            nombre_archivo = partes[1] if len(partes) > 1 else "script_generado.py"
            guardar_ultimo_script(ultimo_texto_ia, nombre_archivo)
            continue

        historial.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=mensaje)]
            )
        )
        registro_texto.append(f"Usuario: {mensaje}")

        print(f"\n{AZUL}Pensando...{RESET}")

        texto_respuesta, modelo_usado = enviar_con_pool(
            cliente, historial, pool_activo, modelo_actual
        )

        ultimo_texto_ia = texto_respuesta

        historial.append(
            types.Content(
                role="model",
                parts=[types.Part.from_text(text=texto_respuesta)]
            )
        )
        registro_texto.append(f"Asistente ({modelo_usado}): {texto_respuesta}")

        print(f"\n{CIAN}Gemini ({modelo_usado}):{RESET}\n{texto_respuesta}\n")


if __name__ == "__main__":
    main()
