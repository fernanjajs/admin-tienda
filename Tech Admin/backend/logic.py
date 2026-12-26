from services.api_client import (
    ApiConnectionError,
    ApiTimeoutError,
    ApiValidationError,
    actualizar_producto,
    obtener_productos,
)


def listar_productos():
    """Devuelve todos los productos disponibles consultando la API central."""
    try:
        return obtener_productos()
    except (ApiConnectionError, ApiTimeoutError) as exc:
        raise RuntimeError(f"No se pudo conectar con la API de productos: {exc}") from exc


def editar_producto(producto_id, nombre, precio, descripcion, categoria):
    """Actualiza un producto mediante la API central.

    Devuelve True si el producto se guardó correctamente, False en caso de
    error de validación o de conexión.
    """
    try:
        precio_num = float(precio)
    except (ValueError, TypeError):
        return False
    if precio_num < 0:
        return False

    try:
        actualizar_producto(
            int(producto_id),
            {
                "nombre": nombre,
                "precio": precio_num,
                "descripcion": descripcion,
                "categoria": categoria,
            },
        )
        return True
    except ApiValidationError:
        return False
    except (ApiConnectionError, ApiTimeoutError):
        return False
