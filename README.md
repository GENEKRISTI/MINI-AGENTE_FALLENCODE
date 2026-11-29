# Mini Agente de Inteligencia Artificial con Python y Gemini

## Datos del proyecto

**Estudiante:** Genesis Caba  
**Matrícula:** 24-SISN-8-014  
**Maestro:** Juancito Peña Vizcaíno  
**Asignatura:** Inteligencia Artificial  


## 1. Introducción

Para este proyecto desarrollé un mini agente de inteligencia artificial utilizando Python y la API de Gemini de Google.

Mi objetivo fue crear un programa que permitiera interactuar con un modelo de inteligencia artificial, realizar consultas y obtener respuestas de manera sencilla desde mi computadora.

Durante el desarrollo utilicé diferentes herramientas y bibliotecas para configurar el entorno, conectar el programa con Gemini y permitir su ejecución.

## 2. Objetivo del proyecto

El objetivo principal de este proyecto fue aprender a desarrollar un agente de inteligencia artificial utilizando Python y conectar una aplicación con un modelo de IA mediante una clave API.

También busqué poner en práctica los conocimientos adquiridos sobre programación, instalación de dependencias y configuración de proyectos.

## 3. Tecnologías y herramientas utilizadas

Para realizar este proyecto utilicé las siguientes herramientas:

- **Python 3.14.10:** lenguaje de programación utilizado para desarrollar el agente.
- **Google Gemini API:** servicio que permite conectar el programa con el modelo de inteligencia artificial.
- **Google Gen AI SDK:** biblioteca utilizada para trabajar con los modelos de Gemini.
- **python-dotenv:** biblioteca utilizada para gestionar las variables de entorno.
- **Visual Studio Code:** editor que utilicé para trabajar con el código.
- **GitHub:** plataforma donde publiqué el proyecto para compartir sus archivos y documentación.

## 4. Estructura del proyecto

Organicé los archivos del proyecto de la siguiente manera:

```text
Agente_IA_Tutorial/
│
├── agente_basico.py
├── iniciar_basico.bat
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

### Descripción de los archivos

- **agente_basico.py:** contiene el código principal del agente de inteligencia artificial.
- **iniciar_basico.bat:** permite iniciar el programa desde Windows.
- **requirements.txt:** contiene las bibliotecas necesarias para ejecutar el proyecto.
- **README.md:** contiene la documentación y las instrucciones de instalación y ejecución.
- **.env:** almacena la clave API de Gemini.
- **.gitignore:** indica los archivos que no deben publicarse en GitHub, como las credenciales privadas y el entorno virtual.

## 5. Instalación y configuración

Para preparar el entorno de trabajo seguí estos pasos:

### Paso 1. Instalar Python

Instalé Python 3.14.10 en mi computadora. Esta herramienta me permitió ejecutar el código del proyecto.

### Paso 2. Instalar Visual Studio Code

Utilicé Visual Studio Code como editor para abrir la carpeta del proyecto, revisar los archivos y trabajar con el código fuente.

### Paso 3. Preparar el entorno virtual

Abrí la terminal dentro de la carpeta del proyecto y ejecuté:

```bash
python -m venv .venv
```

Luego activé el entorno virtual con:

```powershell
.venv\Scripts\Activate.ps1
```

### Paso 4. Instalar las dependencias

Instalé las bibliotecas necesarias utilizando el archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

## 6. Configuración de la API de Gemini

Para conectar mi agente con la inteligencia artificial utilicé una clave API de Google Gemini.

### ¿Cómo obtuve la clave API?

1. Ingresé a [Google AI Studio](https://aistudio.google.com/).
2. Inicié sesión con mi cuenta de Google.
3. Accedí a la sección para obtener una clave API.
4. Generé mi clave y la utilicé para configurar el proyecto.

### Configuración de la clave

Creé un archivo llamado `.env` dentro de la carpeta del proyecto y coloqué la clave de esta manera:

```env
GEMINI_API_KEY=TU_CLAVE_API
```

Reemplacé `TU_CLAVE_API` por mi clave personal.

**Importante:** No publiqué mi clave API en GitHub, ya que es información privada y debe mantenerse protegida.

## 7. Ejecución del proyecto

Después de instalar y configurar las dependencias, ejecuté el programa desde la terminal con:

```bash
python agente_basico.py
```

También preparé el archivo `iniciar_basico.bat` para facilitar el inicio del programa en Windows.

Una vez iniciado, pude interactuar con el agente y realizar consultas mediante la inteligencia artificial de Gemini.

## 8. Funcionalidades del agente

El proyecto cuenta con las funcionalidades implementadas en el programa, entre ellas:

- Interacción con el modelo de inteligencia artificial.
- Envío de consultas y recepción de respuestas.
- Manejo del historial de conversación.
- Selección de modelos, si está habilitada en la aplicación.
- Funciones adicionales de manejo de archivos y herramientas, según las opciones disponibles en el programa.

## 9. Publicación del proyecto en GitHub

Para compartir mi trabajo utilicé GitHub. Seguí estos pasos:

1. Ingresé a mi cuenta de GitHub.
2. Creé un repositorio para el proyecto.
3. Subí los archivos necesarios.
4. Verifiqué que el código fuente estuviera disponible.
5. Comprobé que el repositorio fuera público.
6. Incluí este archivo README.md con las instrucciones necesarias para conocer, instalar, configurar y ejecutar el proyecto.

## 10. Resultado final

Como resultado, desarrollé un mini agente de inteligencia artificial utilizando Python y Gemini. Con este proyecto pude practicar la programación, conocer cómo funciona la conexión con una API y aprender a preparar y publicar un proyecto en GitHub.

La documentación permite que otra persona pueda conocer la estructura del proyecto y seguir los pasos necesarios para instalarlo, configurarlo y ejecutarlo.

---

**Fin de la documentación.**
