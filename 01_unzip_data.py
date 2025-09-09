#-----------------------------------------------------------------------
#librerias
import os
import re
import zipfile
import argparse
import pandas as pd

from tqdm import tqdm
from pymongo import MongoClient
from dotenv import load_dotenv

#----------------------------------------------------------------------
#VARIABLES DE ENTORNO
load_dotenv()

#-----------------------------------------------------------------------
#CONFIG
# Creamos el parser de argumentos
parser = argparse.ArgumentParser(description="Procesa datos de criptomonedas.")
parser.add_argument('--coin', type=str, required=True, help='Nombre de la criptomoneda a procesar (e.g., wif)')

# Parseamos los argumentos
args = parser.parse_args()

coin = args.coin.upper()

print(os.getenv("HOST_MONGODB"))

# #-----------------------------------------------------------------------
con = MongoClient(os.getenv("HOST_MONGODB"))
db = con["cripto"]
col = db[f"{coin.lower()}"]

#-----------------------------------------------------------------------
#DESCOMPRIMIENDO ZIPS
#relative path
path_zip = f"data_raw\\zip\\{coin}"

#listando archivos
ls_zips = os.listdir(path_zip)

#elimiando elementos previamente cargados
col.delete_many({})

for zip_i in tqdm(ls_zips):

    # Ruta al archivo ZIP
    zip_file_path = f'{path_zip}\\{zip_i}'

    # Abrir el archivo ZIP
    with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:

        #cantidad de archivos
        n_file = len(zip_ref.filelist)

        # itera sobre la cantidad de archivos que esten el zip
        for i in range(n_file):

            #obtine el nombre del archivo
            file_name = zip_ref.filelist[i].filename

            #abre el archivo con el nombre indicado
            with zip_ref.open(file_name) as file:

                #lee el archivo xlsx
                df = pd.read_csv(file)
                
            col.insert_many(df.to_dict("records"))

n_data_points = col.count_documents({})
print(f"Se han insertado {n_data_points} puntos de datos en la colección de {os.getenv('HOST_MONGODB')}.")