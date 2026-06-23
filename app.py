from flask import Flask
from routes.product_routes import products_db

app = Flask(__name__) # Crea una instancia de la aplicación Flask, que es el objeto principal de tu aplicación web. Esta instancia se utiliza para configurar la aplicación, registrar rutas y manejar solicitudes HTTP.

app.register_blueprint(products_db, url_prefix="/api/products") # Registra el blueprint products_db en la aplicación Flask. Un blueprint es una forma de organizar un grupo de rutas relacionadas. En este caso, todas las rutas definidas en products_db estarán disponibles bajo el prefijo "/api/products". Por ejemplo, si tienes una ruta definida como @products_db.route("/", methods=["GET"]), esa ruta estará disponible en "/api/products/".

print(app.url_map) # Imprime el mapa de URL de la aplicación Flask. Esto muestra todas las rutas disponibles en la aplicación, junto con los métodos HTTP permitidos para cada ruta. Es útil para verificar que tus rutas se han registrado correctamente y para depurar problemas relacionados con las rutas.

if __name__ == "__main__": # Verifica si el script se está ejecutando directamente (en lugar de ser importado como un módulo). Si es así, ejecuta el bloque de código dentro de esta condición. Esto es una práctica común en Python para asegurarse de que ciertas partes del código solo se ejecuten cuando el script se ejecuta directamente.
    app.run(debug=True) # Inicia el servidor de desarrollo de Flask. El argumento debug=True habilita el modo de depuración, lo que significa que el servidor se reiniciará automáticamente cada vez que realices cambios en el código y mostrará mensajes de error detallados en caso de que ocurra un error durante la ejecución de la aplicación. Esto es útil durante el desarrollo, pero no se recomienda para entornos de producción.