# Almacena los datos en documentos tipo JSON
import pymongo
from pymongo import MongoClient

# Conexion
client = MongoClient("mongodb://localhost:27017/")
db = client["mi_base_de_datos"]
collection = db["mi_coleccion"]