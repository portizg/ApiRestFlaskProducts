from flask import Blueprint, jsonify, request
from bson import ObjectId # para convertir el ObjectId de MongoDB a string para que sea JSON serializable GET por ID
from bson.errors import InvalidId # para manejar errores de ObjectId no válido

# para conectar con la base de datos de Mongo
from database.connection import products_collection

products_db = Blueprint("products", __name__) # crea un Blueprint para organizar las rutas relacionadas con productos

products = [] # lista temporal para almacenar productos antes de conectar con MongoDB, solo para pruebas

@products_db.route("/", methods=["GET"]) # ruta para obtener todos los productos, se conecta con MongoDB para obtener los productos almacenados en la colección
def get_products():

    products = []

    for product in products_collection.find():

        product["_id"] = str(product["_id"])

        products.append(product)

    return jsonify(products)

    # solo para hcer la prueba de que el GET Sirve antes de conectar con MongoDB
    #def get_products():
    # return jsonify({
    #     "message": "API funcionando"
    # })


# ruta para obtener un producto por su ID, se conecta con MongoDB para buscar el producto por su ID en la colección
@products_db.route("/<string:id>", methods=["GET"])
def get_product_by_id(id):

    product = products_collection.find_one(
        {"_id": ObjectId(id)}
    )

    if product is None:
        return jsonify({
            "success": False,
            "message": "Producto no encontrado"
        }), 404

    product["_id"] = str(product["_id"])

    return jsonify(product), 200

# ruta para crear un nuevo producto, se conecta con MongoDB para insertar el nuevo producto en la colección
@products_db.route("/", methods=["POST"])
def create_product():

    data = request.get_json()

    print("Tipo:", type(data))
    print("Contenido:", data)

    product = {
        "name": data["name"],
        "description": data["description"],
        "price": data["price"],
        "stock": data["stock"],
        "category": data["category"]
    }
    ## guarda temporalmente en la lista de productos solo para probar api
    products.append(product) # solo muestra en consola pero no guarda en la base de datos de MongoDB prueba temporal antes de conectar con MongoDB

    # guarda en la base de datos de MongoDB
    result = products_collection.insert_one(product)
    product["_id"] = str(result.inserted_id)
    

    return jsonify(product), 201

# ruta para actualizar un producto por su ID, se conecta con MongoDB para buscar el producto por su ID y actualizarlo en la colección
@products_db.route("/<string:id>", methods=["PUT"])
def update_product(id):

    try:
        object_id = ObjectId(id)
    except InvalidId:
        return jsonify({
            "success": False,
            "message": "Id inválido."
        }), 400

    data = request.get_json()

    update_data = {
        "name": data["name"],
        "description": data["description"],
        "price": data["price"],
        "stock": data["stock"],
        "category": data["category"]
    }

    result = products_collection.update_one(
        {"_id": object_id},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        return jsonify({
            "success": False,
            "message": "Producto no encontrado."
        }), 404

    product = products_collection.find_one({"_id": object_id})
    product["_id"] = str(product["_id"])

    return jsonify(product), 200


# ruta para eliminar un producto por su ID, se conecta con MongoDB para buscar el producto por su ID y eliminarlo de la colección
@products_db.route("/<string:id>", methods=["DELETE"])
def delete_product(id):

    try:
        object_id = ObjectId(id)
    except InvalidId:
        return jsonify({
            "success": False,
            "message": "El id no tiene un formato válido."
        }), 400

    result = products_collection.delete_one(
        {"_id": object_id}
    )

    if result.deleted_count == 0:
        return jsonify({
            "success": False,
            "message": "Producto no encontrado."
        }), 404

    return jsonify({
        "success": True,
        "message": "Producto eliminado correctamente."
    }), 200