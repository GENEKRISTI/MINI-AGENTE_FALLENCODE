# 💜 FALLENCODE
## Mini Agente de Inteligencia Artificial con Google Gemini

**Estudiante:** Genesis Caba  
**Matrícula:** 24-SISN-8-014  
**Maestro:** Juancito Peña  
**Asignatura:** Inteligencia Artificial  
**Proyecto:** Desarrollo de un Mini Agente de Inteligencia Artificial con Python y Gemini

---

## 1. Descripción del proyecto

FALLENCODE es un mini agente de inteligencia artificial desarrollado en Python e integrado con la API de Google Gemini.

El proyecto permite interactuar con un asistente desde la terminal de Windows. Su función es responder preguntas, mantener conversaciones, ayudar con programación, consultar información web y trabajar con archivos locales.

También incorpora un sistema de selección y respaldo de modelos Gemini, herramientas para guardar conversaciones y funcionalidades para almacenar código generado por la inteligencia artificial.

## 2. Objetivos del proyecto

- Desarrollar un agente de inteligencia artificial utilizando Python.
- Integrar los servicios de Google Gemini mediante su API.
- Implementar herramientas para leer y guardar archivos locales.
- Incorporar consultas de información web.
- Crear un sistema de selección y respaldo de modelos.
- Permitir guardar conversaciones y código generado.
- Facilitar la ejecución del agente desde Windows.

## 3. Características principales

### Conversación con Gemini
Permite interactuar con el modelo de inteligencia artificial, realizar preguntas, solicitar explicaciones y recibir respuestas en español.

### Sistema de modelos
Permite visualizar y seleccionar diferentes modelos Gemini. También incorpora un sistema de respaldo que intenta utilizar otros modelos cuando se presentan errores de disponibilidad o límites de solicitudes.

### Herramientas locales
- `leer_local`: permite leer archivos de texto y consultar el contenido de carpetas.
- `guardar_local`: permite crear y guardar archivos en el proyecto.

### Consultas web
La función `ver_web_o_buscar` permite consultar páginas web y realizar búsquedas mediante DuckDuckGo Instant Answer.

### Administración de conversaciones
Permite guardar las conversaciones en archivos de texto y abrirlas mediante el Bloc de notas de Windows.

### Guardado de código
Permite extraer el código generado por Gemini y guardarlo en un archivo utilizando el comando `script`.

## 4. Tecnologías utilizadas

| Tecnología | Descripción |
|---|---|
| Python | Lenguaje principal de programación. |
| Google Gemini API | Servicio de inteligencia artificial. |
| Google Gen AI SDK | Biblioteca para conectarse con Gemini. |
| python-dotenv | Administración de variables de entorno. |
| Requests | Realización de solicitudes HTTP. |
| BeautifulSoup4 | Extracción de contenido de páginas HTML. |
| Visual Studio Code | Entorno de desarrollo utilizado. |
| Windows | Sistema operativo de ejecución. |

## 5. Librerías y dependencias

El proyecto utiliza las siguientes librerías:

- `google-genai`
- `python-dotenv`
- `requests`
- `beautifulsoup4`

Estas dependencias están especificadas en el archivo `requirements.txt`.

## 6. Requisitos previos

Antes de instalar el proyecto, es necesario contar con:

- Windows 10 o Windows 11.
- Python 3.10 o superior.
- Visual Studio Code (recomendado).
- Conexión a Internet.
- Una cuenta de Google.
- Una API Key de Google Gemini.

## 7. Instalación del proyecto

### Paso 1. Descargar el proyecto

Clonar el repositorio desde GitHub:

```bash
git clone https://github.com/USUARIO/Agente_Gemini_Fallencode.git
```

Entrar en la carpeta del proyecto:

```bash
cd Agente_Gemini_Fallencode
```

También es posible descargar el proyecto utilizando la opción **Code → Download ZIP** de GitHub.

### Paso 2. Crear el entorno virtual

Ejecutar en la terminal:

```bash
python -m venv .venv
```

### Paso 3. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Si se utiliza CMD:

```cmd
.venv\Scripts\activate.bat
```

### Paso 4. Instalar las dependencias

Con el entorno virtual activado, ejecutar:

```bash
pip install -r requirements.txt
```

## 8. Obtener la API Key de Google Gemini

Para que FALLENCODE pueda comunicarse con Gemini, necesita una clave de acceso denominada API Key.

Seguir estos pasos:

1. Entrar en Google AI Studio:

   https://aistudio.google.com/app/apikey

2. Iniciar sesión con una cuenta de Google.
3. Crear una API Key.
4. Copiar la clave generada.
5. Configurarla en el proyecto.

**Importante:** La API Key es privada. No debe publicarse en GitHub ni compartirse con otras personas.

## 9. Configuración de la API Key

En la carpeta principal del proyecto se encuentra el archivo `.env.example`.

Crear una copia llamada `.env` y colocar la clave de Gemini de esta manera:

```env
GEMINI_API_KEY=PEGA_AQUI_TU_API_KEY
```

Guardar los cambios.

El programa utiliza `python-dotenv` para cargar automáticamente la clave desde el archivo `.env`.

**Nota de seguridad:** El archivo `.env` debe permanecer privado y estar incluido en `.gitignore` para evitar que se publique en GitHub.

## 10. Ejecución del proyecto

Existen dos maneras de ejecutar FALLENCODE.

### Opción 1. Desde la terminal

Con el entorno virtual activado:

```bash
python agente.py
```

### Opción 2. Desde Windows

Ejecutar mediante doble clic:

```text
iniciar_fallencode.bat
```

Este archivo permite iniciar el agente desde Windows sin tener que escribir manualmente el comando en la terminal.

Al ejecutarse, aparecerá la interfaz de FALLENCODE con el modelo activo y los comandos disponibles.

## 11. Comandos disponibles

| Comando | Función |
|---|---|
| `/modelos` | Muestra los modelos disponibles y permite seleccionar uno. |
| `/limpiar` | Limpia el historial de la conversación actual. |
| `/guardar` | Guarda la conversación en un archivo de texto. |
| `/notepad` | Guarda la conversación y la abre en el Bloc de notas. |
| `script nombre.py` | Guarda el código de la última respuesta en un archivo. |
| `/salir` | Cierra el agente. |

## 12. Estructura del proyecto

La organización general de los archivos es la siguiente:

```text
Agente_Gemini_Fallencode/
│
├── agente.py
├── agente_basico.py
│
├── iniciar_fallencode.bat
├── iniciar_basico.bat
│
├── requirements.txt
├── .env.example
├── .gitignore
│
├── README.md
│
└── historial_chats/
```

### Descripción de los archivos

| Archivo o carpeta | Función |
|---|---|
| `agente.py` | Código principal del agente FALLENCODE. |
| `agente_basico.py` | Versión básica del agente, si se incluye en el repositorio. |
| `iniciar_fallencode.bat` | Permite ejecutar la versión principal desde Windows. |
| `iniciar_basico.bat` | Permite ejecutar la versión básica, si está disponible. |
| `requirements.txt` | Contiene las dependencias necesarias. |
| `.env.example` | Plantilla para configurar la API Key. |
| `.gitignore` | Evita publicar archivos privados o innecesarios. |
| `README.md` | Documentación general del proyecto. |
| `historial_chats/` | Carpeta donde se almacenan las conversaciones guardadas. |

El entorno virtual `.venv` se crea durante la instalación y no es necesario subirlo al repositorio.

## 13. Configuración del archivo .gitignore

Para proteger la información privada y evitar subir archivos innecesarios, se utiliza el siguiente contenido:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

De esta manera, la API Key y los archivos temporales de Python no se publican en GitHub.

## 14. Funcionamiento del sistema de respaldo de modelos

FALLENCODE incorpora una lista de modelos Gemini que permite intentar utilizar alternativas cuando un modelo presenta problemas.

Entre los errores que pueden presentarse están:

- Error 503: el servicio está temporalmente sobrecargado.
- Error 429: se ha superado el límite de solicitudes permitido.
- Errores de disponibilidad: un modelo puede no estar disponible para una cuenta determinada.

La disponibilidad de los modelos y sus límites dependen de Google Gemini y del tipo de acceso de la API.

El sistema de respaldo intenta continuar con otros modelos configurados en el proyecto, aunque no garantiza que siempre exista uno disponible.

## 15. Seguridad del proyecto

Se deben tener en cuenta las siguientes recomendaciones:

- No publicar la API Key.
- No subir el archivo `.env`.
- No compartir contraseñas ni credenciales.
- Mantener actualizado el archivo `requirements.txt`.
- Evitar incluir archivos personales en el repositorio.
- Revisar los archivos antes de publicarlos en GitHub.

## 16. Publicación en GitHub

Para entregar el proyecto:

1. Crear un repositorio en GitHub.
2. Asignarle el nombre `Agente_Gemini_Fallencode`.
3. Configurarlo como **Public**.
4. Subir el código fuente y los archivos necesarios.
5. Incluir el archivo `README.md` en la carpeta principal.
6. Verificar que `.env` y `.venv` no estén publicados.
7. Abrir el repositorio sin iniciar sesión para comprobar que sea accesible.

El enlace del repositorio será el que se compartirá para la evaluación del proyecto.

## 17. Conclusión

FALLENCODE representa la aplicación práctica de conocimientos de programación en Python e integración de servicios de inteligencia artificial.

Mediante la API de Google Gemini, el uso de herramientas locales, las consultas web y el sistema de respaldo de modelos, se desarrolló un asistente interactivo que permite realizar diferentes tareas desde la terminal.

Este proyecto demuestra cómo Python puede utilizarse para desarrollar soluciones que integran inteligencia artificial y automatización de tareas.

---

**Proyecto desarrollado por:** Genesis Caba  
**Matrícula:** 24-SISN-8-014  
**Maestro:** Juancito Peña  
**Asignatura:** Inteligencia Artificial

**FALLENCODE – Inteligencia artificial aplicada a la programación. 💜**
