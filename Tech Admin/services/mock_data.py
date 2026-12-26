PRODUCTOS = [
    {"id": 1, "nombre": "Laptop Pro 15", "precio": 1299.99, "descripcion": "Laptop de alto rendimiento para trabajo y diseño", "categoria": "Computadoras"},
    {"id": 2, "nombre": "Mouse Inalámbrico", "precio": 29.99, "descripcion": "Mouse ergonómico con conectividad inalámbrica", "categoria": "Accesorios"},
    {"id": 3, "nombre": "Teclado Mecánico", "precio": 89.99, "descripcion": "Teclado mecánico con switches azules y retroiluminación", "categoria": "Accesorios"},
    {"id": 4, "nombre": "Monitor 27\" 4K", "precio": 449.99, "descripcion": "Monitor de 27 pulgadas con resolución 4K UHD", "categoria": "Pantallas"},
    {"id": 5, "nombre": "Auriculares Pro", "precio": 199.99, "descripcion": "Auriculares con cancelación de ruido activa", "categoria": "Audio"},
]

def obtener_productos():
    """Devuelve la lista de productos de demostración."""
    return list(PRODUCTOS)

def buscar_producto_por_id(producto_id):
    """Devuelve un producto por su ID o None si no existe."""
    for producto in PRODUCTOS:
        if producto["id"] == producto_id:
            return producto
    return None

def actualizar_producto(producto_id, nombre, precio, descripcion, categoria):
    """Actualiza los datos de un producto existente."""
    producto = buscar_producto_por_id(producto_id)
    if producto is None:
        return False
    producto["nombre"] = nombre
    producto["precio"] = precio
    producto["descripcion"] = descripcion
    producto["categoria"] = categoria
    return True
