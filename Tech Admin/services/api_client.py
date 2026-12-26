"""Cliente HTTP para la API central de Tech Store.

Utiliza únicamente la biblioteca estándar de Python (urllib) para no
añadir dependencias externas al proyecto.
"""

import json
import socket
import urllib.error
import urllib.request
from typing import Any


BASE_URL = "http://127.0.0.1:8000"
TIMEOUT_SECONDS = 10


class ApiError(Exception):
    """Error base de la API de Tech Store."""


class ApiConnectionError(ApiError):
    """No se pudo establecer conexión con la API."""


class ApiTimeoutError(ApiError):
    """Se agotó el tiempo de espera al consultar la API."""


class ApiValidationError(ApiError):
    """La API devolvió un error de validación (HTTP 422)."""


def _request(method: str, path: str, payload: dict | None = None) -> Any:
    """Efectúa una petición HTTP a la API y devuelve el cuerpo JSON decodificado."""
    url = f"{BASE_URL}{path}"
    headers: dict[str, str] = {"Accept": "application/json"}
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SECONDS) as response:
            raw = response.read()
            if not raw:
                return None
            return json.loads(raw.decode("utf-8"))
    except urllib.error.HTTPError as exc:
        try:
            detalle = json.loads(exc.read().decode("utf-8"))
        except Exception:
            detalle = {"msg": str(exc)}
        raise ApiValidationError(detalle) from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, socket.timeout):
            raise ApiTimeoutError(str(exc)) from exc
        raise ApiConnectionError(str(exc)) from exc


def obtener_productos() -> list[dict[str, Any]]:
    """Obtiene el listado completo de productos desde la API central."""
    datos = _request("GET", "/productos")
    return datos if isinstance(datos, list) else []


def obtener_producto_por_id(producto_id: int) -> dict[str, Any] | None:
    """Obtiene un producto por su identificador o None si no existe."""
    datos = _request("GET", f"/productos/{producto_id}")
    return datos if isinstance(datos, dict) else None


def actualizar_producto(producto_id: int, campos: dict[str, Any]) -> dict[str, Any]:
    """Actualiza parcialmente un producto mediante PATCH y devuelve la respuesta."""
    return _request("PATCH", f"/productos/{producto_id}", payload=campos)
