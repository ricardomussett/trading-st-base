# Trading ST Base - Sistema de Procesamiento de Datos de Criptomonedas

## 📋 Descripción

Este proyecto es un sistema de procesamiento y almacenamiento de datos históricos de criptomonedas para análisis de trading. El sistema extrae datos de archivos ZIP, los procesa y los almacena tanto en MongoDB como en ChromaDB para análisis vectorial.

## 🏗️ Arquitectura del Proyecto

```
trading-st-base/
├── 01_unzip_data.py          # Script para descomprimir y cargar datos en MongoDB
├── 02_save_in_chromadb.py    # Script para procesar datos y guardar en ChromaDB
├── requirements.txt           # Dependencias del proyecto
├── data_raw/                 # Datos sin procesar
│   └── zip/                  # Archivos ZIP con datos históricos
│       ├── BTC/              # Datos de Bitcoin (2020-2025)
│       └── WIF/              # Datos de WIF (2024-2025)
├── point/                    # Documentación adicional
│   └── download_data.txt     # Enlaces para descargar datos
└── venv/                     # Entorno virtual de Python
```

## 🚀 Características Principales

- **Procesamiento de Datos Masivos**: Maneja archivos ZIP con datos históricos de criptomonedas
- **Almacenamiento Dual**: MongoDB para datos estructurados y ChromaDB para análisis vectorial
- **Normalización de Datos**: Procesa series temporales para análisis de patrones
- **Configuración Flexible**: Soporte para múltiples criptomonedas
- **Procesamiento por Lotes**: Optimizado para grandes volúmenes de datos

## 📦 Dependencias Principales

- **pandas**: Manipulación y análisis de datos
- **pymongo**: Cliente de MongoDB
- **chromadb**: Base de datos vectorial
- **tqdm**: Barras de progreso
- **python-dotenv**: Gestión de variables de entorno

## ⚙️ Configuración

### 1. Instalación de Dependencias

```bash
pip install -r requirements.txt
```

### 2. Variables de Entorno

Crear un archivo `.env` con las siguientes variables:

```env
# MongoDB
HOST_MONGODB=mongodb://localhost:27017

# ChromaDB
HOST_CHROMADB_IP=localhost
PORT_CHROMADB_PORT=8000

# Configuración de Criptomoneda
NAME_COIN=wif
```

## 🔧 Uso

### Paso 1: Procesar Datos ZIP

```bash
python 01_unzip_data.py --coin wif
```

Este script:
- Descomprime archivos ZIP de la criptomoneda especificada
- Carga los datos CSV en MongoDB
- Limpia la colección anterior antes de insertar nuevos datos

### Paso 2: Procesar para ChromaDB

```bash
python 02_save_in_chromadb.py
```

Este script:
- Lee datos desde MongoDB
- Normaliza las series temporales
- Crea vectores de 60 puntos de datos
- Almacena en ChromaDB para análisis vectorial

## 📊 Estructura de Datos

### Datos de Entrada (CSV)
- `open_time`: Timestamp de apertura
- `open`: Precio de apertura
- `high`: Precio más alto
- `low`: Precio más bajo
- `close`: Precio de cierre
- `volume`: Volumen de transacciones

### Procesamiento
- **Normalización**: Los precios se normalizan usando min-max scaling
- **Ventanas**: Se crean ventanas de 60 puntos de datos
- **Metadatos**: Se almacenan timestamps de inicio y fin de cada ventana

## 🗄️ Bases de Datos

### MongoDB
- **Base de datos**: `cripto`
- **Colecciones**: Una por criptomoneda (ej: `btc`, `wif`)
- **Uso**: Almacenamiento de datos históricos crudos

### ChromaDB
- **Colecciones**: Una por criptomoneda
- **Vectores**: Series temporales normalizadas de 60 puntos
- **Uso**: Análisis de similitud y patrones

## 📈 Criptomonedas Soportadas

- **BTC**: Bitcoin (datos desde 2020 hasta 2025)
- **WIF**: WIF (datos desde 2024 hasta 2025)

## 🔗 Fuentes de Datos

El proyecto incluye enlaces a fuentes de datos oficiales:
- [Binance Data](https://data.binance.vision/?prefix=data/futures/um/)

## 🛠️ Requisitos del Sistema

- Python 3.8+
- MongoDB
- ChromaDB
- Suficiente espacio en disco para datos históricos

## 📝 Notas de Desarrollo

- Los scripts están optimizados para procesar grandes volúmenes de datos
- Se utiliza procesamiento por lotes para evitar problemas de memoria
- Los datos se normalizan para mejorar el análisis vectorial
- El sistema es escalable para agregar nuevas criptomonedas

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

...

## 📞 Contacto

Para preguntas o soporte, por favor abrir un issue en el repositorio. 