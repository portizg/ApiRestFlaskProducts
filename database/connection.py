from pymongo import MongoClient
from config import Config

client = MongoClient(Config.MONGO_URI) # Crea una conexión entre tu aplicación Python y el servidor de MongoDB Atlas

db = client[Config.DATABASE_NAME] # Selecciona la base de datos que quieres usar, en este caso "products_db" que es el valor de DATABASE_NAME en tu archivo .env

products = db[Config.COLLECTION_NAME] # Selecciona la colección dentro de la base de datos, en este caso "products" que es el valor de COLLECTION_NAME en tu archivo .env

# COncetar para qeu guarde en mongoDB
products_collection = db[Config.COLLECTION_NAME] # Crea una variable products_collection que representa la colección de productos en la base de datos MongoDB. Esta variable se usará para realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) en la colección de productos.