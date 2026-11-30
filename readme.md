# Proyecto obtención de datos y EDA

**Creado por:** Onai Oviedo y Alex Negre

## 1. Objetivo del programa

El objetivo es obtener un análisis exploratorio de datos (EDA) de las listas musicales de fin de año entre **2005 y 2025**. Con este programa podrás generar distintas gráficas y consultar estadísticas para analizar estos datos.

## 2. De dónde hemos sacado los datos

* **Web Scraping:** Extraído de [Official Charts](https://officialcharts.com).
* **API:** Información extraída de [API de Deezer](https://api.deezer.com).

## 3. Dónde descargar el proyecto

1. Ve al repositorio en GitHub: [Proyecto-obtencion-de-datos-y-EDA](https://github.com/Alexnegre05/Proyecto-obtencion-de-datos-y-EDA).
2. Haz clic en el botón **Code** y selecciona **Download ZIP**.
3. Descomprime el archivo `.zip` en tu ordenador.

## 4. Qué librerías y programas instalar

### 4.1 Programas
* **Python:** Descarga e instala Python desde [python.org/downloads](https://www.python.org/downloads/) buscando la versión **3.14**, que es con la que se ha desarrollado este programa.
* **Editor de código:** Se recomienda instalar **VS Code** (aunque sirve cualquier otro). Una vez abierto, abre desde ahí la carpeta descomprimida del apartado anterior (`Proyecto-obtencion-de-datos-y-EDA`).

### 4.2 Librerías
Antes de ejecutar nada necesitarás lanzar comandos desde la terminal. Para abrirla en VS Code, pulsa arriba del todo en **Terminal > New Terminal**.

Asegúrate de estar dentro de la carpeta `Proyecto-obtencion-de-datos-y-EDA` y ejecuta el siguiente comando para instalar todas las librerías externas:

```bash
pip install pandas numpy beautifulsoup4 curl_cffi requests matplotlib
```

**Librerías externas:**
* `pandas`
* `numpy`
* `beautifulsoup4` *(en el código se importa como `bs4`)*
* `curl_cffi`
* `requests`
* `matplotlib`

**Módulos que vienen por defecto en Python (no hacer `pip install`):**
* `os`
* `re`
* `time`
* `json`
* `unicodedata`
* `pathlib`

## 5. Organización de las carpetas

Hay **6 carpetas principales**, un archivo `.gitignore`, un `main.py` y este propio `README.md`:

* **`.gitignore`**: Sirve para que Git no suba ciertos archivos temporales o pesados al repositorio (no se suele modificar).
* **`README.md`**: Guía de instalación y uso del proyecto.

### 5.1 `main.py`
Es el programa principal donde se ejecuta el menú y puedes crear todas las gráficas:
* **Opción 1:** Ejecuta el *web scraping*.
* **Opción 2:** Consulta la API de Deezer.
* **Opción 3:** Junta los dos CSV y te permite crear las gráficas eligiendo el tipo de gráfico y la variable que quieras.
* **Opción 4:** Muestra estadísticas descriptivas sobre las variables obtenidas.

> **Importante:** Ejecuta las opciones **3 y 4** únicamente si en la carpeta `data/processed` existe `deezer_canciones_preparado.csv`, y en `data/raw` existen `deezer_canciones.csv` y `officialcharts_2005_2025.csv` (datos obtenidos de la API y del *web scraping*, respectivamente). Si has borrado alguno de estos CSV, ejecuta primero la **opción 1** o la **opción 2**.

### 5.2 `graficos`
Aquí se encuentra el código donde se generan todos los tipos de gráficas (**barras, boxplot de outliers, dispersión, histograma y mapa de calor**), así como una subcarpeta llamada `imagenes` donde se guardan en formato `.png` todas las gráficas creadas y algunas de ejemplo.

### 5.3 `data`
Almacena todos los archivos `.csv` y `.json` para no tener que repetir el *web scraping* o las llamadas a la API constantemente:
* **`raw`:** Datos obtenidos originalmente sin modificar.
* **`processed`:** Datos limpios y preparados para el análisis.

### 5.4 `calculos`
Contiene el archivo `.py` donde se calculan las estadísticas descriptivas (media/mitjana, mediana, moda, varianza y desviaciones) de las variables.

### 5.5 `comun`
Incluye utilidades compartidas por todo el programa:
* Un script que estandariza y normaliza los datos (usado al generar las gráficas).
* `fusionar_dataframes`: archivo que une los dos CSV (API y *web scraping*) en uno solo.
* `try_except`: funciones creadas para gestionar excepciones y evitar que el usuario tenga errores de tipo al introducir datos.

### 5.6 `web_scraping`
Se encarga de extraer los datos de la página web y guardarlos en un CSV. Incluye `poner_comas_csv` (adapta el archivo CSV para poder cargarlo como DataFrame de pandas) y `crear_dataframe_web_scraping` (convierte ese CSV a formato pandas y muestra los datos iniciales).

### 5.7 `api`
* `api_deezer.py`: Extrae los datos de la API de Deezer (puede tardar varios minutos) y guarda el archivo original sin limpiar en `data/raw/deezer_canciones.csv`.
* `dataframe_api.py`: Limpia ese DataFrame corrigiendo errores e imputando valores cuando es necesario.
* `info.py`: Muestra información relevante sobre el DataFrame, acompañado de un archivo `.md` propio con detalles adicionales sobre los datos extraídos.
