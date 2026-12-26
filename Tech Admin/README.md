# Tech Admin

Aplicación administrativa de escritorio para Tech Store, desarrollada con Python y Flet.

## Estructura

- `main.py`: punto de entrada de la aplicación.
- `frontend/`: interfaces, pantallas y componentes visuales.
- `backend/`: operaciones, validaciones y reglas de negocio.
- `services/`: datos ficticios y servicios temporales.
- `assets/`: imágenes, fuentes y otros recursos visuales.
- `requirements.txt`: dependencias del proyecto.

## Ejecución

```bash
python main.py
```

La aplicación se abre como ventana de escritorio. Para ejecución web:

```bash
ft run main.py --web
```

## Personalización

- Colores y textos: edita `frontend/app.py` y `frontend/views/products.py`.
- Datos de demostración: edita `services/mock_data.py`.
