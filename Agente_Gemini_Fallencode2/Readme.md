# 💜 FALLENCODE – Agente de Inteligencia Artificial con Gemini

## 1. Presentación del proyecto

FALLENCODE es un agente de inteligencia artificial desarrollado en Python e integrado con la API de Google Gemini.

Su objetivo es permitir que el usuario interactúe con una inteligencia artificial desde una consola de Windows, realice consultas, obtenga información, lea y guarde archivos locales y ejecute diferentes tareas mediante instrucciones escritas.

El agente también cuenta con un sistema de selección y respaldo de modelos, que permite intentar utilizar otros modelos cuando uno presenta problemas de disponibilidad.

## 2. Datos académicos

| Información | Datos |
|---|---|
| Estudiante | Genesis Caba |
| Matrícula | 24-SISN-8-014 |
| Docente | Juancito Peña |
| Asignatura | Inteligencia Artificial |
| Proyecto | FALLENCODE |

## 3. Tecnologías utilizadas

- **Python:** lenguaje utilizado para desarrollar el agente.
- **Google Gemini API:** permite conectar el programa con la inteligencia artificial.
- **Google Gen AI SDK:** facilita la comunicación con Gemini.
- **Python-dotenv:** permite cargar la API Key desde el archivo `.env`.
- **Requests:** permite realizar solicitudes a servicios web.
- **BeautifulSoup4:** permite extraer texto de páginas web.
- **Visual Studio Code:** entorno utilizado para desarrollar el proyecto.

## 4. Funciones principales

FALLENCODE cuenta con las siguientes herramientas:

| Herramienta | Función |
|---|---|
| `leer_local` | Lee archivos de texto y muestra el contenido de carpetas. |
| `guardar_local` | Crea y guarda archivos en el equipo. |
| `ver_web_o_buscar` | Consulta información web o descarga el contenido de una página. |
| Gemini | Procesa las instrucciones y genera respuestas. |

### Ejemplos de uso

**Conversar con Gemini:**
```text
¿Qué es la inteligencia artificial?
```

**Leer un archivo:**
```text
Lee el archivo requirements.txt.
```

**Crear archivos de texto:**
```text
Crea dos publicaciones cortas sobre tecnología y guárdalas en post1.txt y post2.txt.
```

**Crear un archivo SQL:**
```text
Crea un archivo TiendaDB.sql con una instrucción para crear la base de datos TiendaDB.
```

**Crear una carpeta y guardar información:**
```text
Crea la carpeta MiProyecto y guarda dentro informacion.txt.
```

**Buscar información en la web:**
```text
Busca información sobre inteligencia artificial.
```

## 5. Comandos del agente

| Comando | Descripción |
|---|---|
| `/modelos` | Muestra el catálogo de modelos disponibles. |
| `/limpiar` | Limpia la conversación actual. |
| `/guardar` | Guarda la conversación en un archivo de texto. |
| `/notepad` | Guarda y abre la conversación en el Bloc de notas. |
| `script nombre.py` | Guarda el código de la última respuesta en un archivo. |
| `/salir` | Cierra el agente. |

## 6. Sistema de modelos

FALLENCODE dispone de un catálogo de modelos Gemini y un sistema automático de respaldo.

Cuando un modelo presenta errores temporales de disponibilidad, el agente puede intentar utilizar otro modelo de su lista.

Esto permite mantener la continuidad de la conversación cuando alguno de los modelos no está disponible.

## 7. Instalación y ejecución en Windows

### Requisitos
- Windows.
- Python 3.10 o superior.
- Una API Key de Google Gemini.
- Visual Studio Code (recomendado).

### Instalación

1. Descargar o clonar el proyecto.
2. Abrir la carpeta del proyecto.
3. Crear y activar el entorno virtual.
4. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

5. Crear un archivo `.env` y colocar la API Key:

```env
GEMINI_API_KEY=TU_API_KEY
```

6. Ejecutar el archivo:

```bash
python agente.py
```

También se puede iniciar mediante el archivo `iniciar_fallencode.bat`, haciendo doble clic desde Windows.

## 8. Estructura del proyecto

```text
Agente_Gemini_Fallencode2/
│
├── .venv/
├── historial_chats/
├── .env
├── .env.example
├── .gitignore
├── agente.py
├── agente_basico.py
├── requirements.txt
├── iniciar_basico.bat
├── iniciar_fallencode.bat
└── README.md
```

## 9. Seguridad

La API Key se almacena en un archivo `.env` para evitar escribirla directamente en el código.

El archivo `.env` y el entorno virtual `.venv` deben permanecer fuera del repositorio público mediante el archivo `.gitignore`.

**Importante:** nunca se debe publicar la API Key en GitHub.

## 10. Objetivo del proyecto

Desarrollar un agente de inteligencia artificial que integre Python con Google Gemini, incorporando herramientas para trabajar con archivos locales, consultar información web y administrar conversaciones.

FALLENCODE demuestra cómo la inteligencia artificial puede integrarse con la programación para facilitar tareas y ofrecer soluciones mediante instrucciones en lenguaje natural.

---

**Proyecto académico – Inteligencia Artificial**  
**FALLENCODE 💜**