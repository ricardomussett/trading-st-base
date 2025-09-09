#libreria
import pandas as pd
from tqdm import tqdm
import chromadb
from chromadb.config import Settings
import os
from pymongo import MongoClient
from dotenv import load_dotenv

#----------------------------------------------------------------------
#VARIABLES DE ENTORNO
load_dotenv()

#-----------------------------------------------------------------------
#CONFIG
# Creamos el parser de argumentos
coin = os.getenv("NAME_COIN").lower()

#-----------------------------------------------------------------------
#BASE DE DATOS

#-----------------------------------------------------------------------
#MONGO
print(f"Conectando con MongoDB {os.getenv('HOST_MONGODB')}")
try:
    con = MongoClient(os.getenv("HOST_MONGODB"), serverSelectionTimeoutMS=5000)
    con.server_info()  # Test connection
    db = con["cripto"]
    col = db[coin]
    print(f"Conexión exitosa. Documentos en colección: {col.count_documents({})}")
except Exception as e:
    print(f"Error conectando a MongoDB: {e}")
    exit()

#-----------------------------------------------------------------------
#ChromaDB
# Configuración de ChromaDB
print(f"conectando con ChromaDB {os.getenv('HOST_CHROMADB_IP')}")

#client = chromadb.PersistentClient(path=os.getenv('PATH_CHROMADB'), settings=Settings(anonymized_telemetry=False))

# Configuración del cliente HTTP
try:
    client = chromadb.HttpClient(
        host=os.getenv("HOST_CHROMADB_IP"),
        port=os.getenv("PORT_CHROMADB_PORT"),
        settings=Settings(
            anonymized_telemetry=False,
            allow_reset=True
        )
    )
    print("Conexión a ChromaDB exitosa")
except Exception as e:
    print(f"Error conectando a ChromaDB: {e}")
    exit()

#-----------------------------------------------------------------------
#ELIMINANDO COLECCION
print("eliminando coleccion en db")
# Eliminando la coleccion si existe
try:
    client.delete_collection(name=coin)
except Exception as e:
    print(e)

print("creando coleccion en db")
# Crear una colección
collection = client.create_collection(name=coin)

#-----------------------------------------------------------------------
#DATA

#data
print("Obteniendo Data")
# df = pd.read_excel(f"data_raw\\df_{coin}_{name}.xlsx")
cursor = col.find().sort("open_time", 1)
df = pd.DataFrame.from_records(cursor)

if len(df) == 0:
    print("No hay datos en MongoDB")
    exit()

print("numero de datapoints en mongo ",len(df))

df['date'] = pd.to_datetime(df['open_time'], unit='ms')
df = df.sort_values('open_time').reset_index(drop=True)


#-----------------------------------------------------------------------
# NORMALIZACIÓN Y CREACIÓN DE VECTORES
n_points = 60

def normalize_window(window_data, method='minmax'):
    """
    Normaliza una ventana de datos
    """
    if method == 'minmax':
        return (window_data - window_data.min()) / (window_data.max() - window_data.min() + 1e-8)
    elif method == 'zscore':
        return (window_data - window_data.mean()) / (window_data.std() + 1e-8)
    else:
        return window_data / window_data.max()

ls_vector, ls_metadatos, ls_ids = [], [], []


print("Generando vectores para ChromaDB...")

for i in tqdm(range(len(df) - n_points)):

    n_start = i
    n_stop = i + n_points

    df_aux = df.iloc[n_start:n_stop].copy()

    #normalizacion
    close_prices = df_aux['close'].values
    normalized_prices = normalize_window(close_prices, method='minmax')

    # df_aux['close_nor1'] = (df_aux.close - df_aux.close.min()) / (df_aux.close.max() - df_aux.close.min())
    # df_aux['close_nor2'] = df_aux.close / df_aux.close.max()
    # vector = df_aux.close_nor1.to_list()

    vector = normalized_prices.tolist()

    metadatos = {
        "open_time_min": str(df_aux.open_time.min()), 
        "open_time_max": str(df_aux.open_time.max())
        }

    ids = i

    ls_vector.append(vector)
    ls_metadatos.append(metadatos)
    ls_ids.append(str(ids))

#-----------------------------------------------------------------------
#GUARDANDO EN CHROMADB
print("guardando en chromadb")
print("numero de datapoints en chromadb ",len(ls_vector))

#guardando en chromadb
batch_size = 2500

for i in tqdm(range(0, len(ls_vector), batch_size)):

    # creacion de batch
    batch_vector = ls_vector[i:i + batch_size]
    batch_metadatos = ls_metadatos[i:i + batch_size]
    batch_ids = ls_ids[i:i + batch_size]

    #guardando en base de datos vectoria
    collection.add(ids=batch_ids,embeddings=batch_vector, metadatas=batch_metadatos)