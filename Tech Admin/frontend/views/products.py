import flet as ft
from backend.logic import editar_producto, listar_productos


def crear_vista_productos(page: ft.Page):
    """Crea la vista de productos con tabla desplazable y panel lateral de edición."""
    mensaje_error = ft.Text(value="", color=ft.Colors.RED_700, size=14)

    tabla = ft.DataTable(
        columns=[
            ft.DataColumn(ft.Text("ID")),
            ft.DataColumn(ft.Text("Nombre")),
            ft.DataColumn(ft.Text("Precio")),
            ft.DataColumn(ft.Text("Categoría")),
            ft.DataColumn(ft.Text("Acciones")),
        ],
        rows=[],
        expand=True,
    )

    def cargar_productos():
        """Obtiene productos de la API; muestra error si falla la conexión."""
        try:
            return listar_productos()
        except RuntimeError as exc:
            mensaje_error.value = str(exc)
            page.update()
            return []

    def actualizar_tabla():
        tabla.rows.clear()
        for p in cargar_productos():
            tabla.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(p["id"]))),
                        ft.DataCell(ft.Text(p["nombre"])),
                        ft.DataCell(ft.Text(f"${p['precio']:.2f}")),
                        ft.DataCell(ft.Text(p["categoria"])),
                        ft.DataCell(
                            ft.IconButton(
                                icon=ft.Icons.EDIT,
                                tooltip="Editar producto",
                                on_click=lambda e, pid=p["id"]: abrir_editor(pid),
                            )
                        ),
                    ]
                )
            )
        page.update()

    # Campos del formulario de edición (panel lateral)
    campo_nombre = ft.TextField(label="Nombre", width=280)
    campo_precio = ft.TextField(label="Precio", width=280)
    campo_descripcion = ft.TextField(label="Descripción", width=280)
    campo_categoria = ft.TextField(label="Categoría", width=280)
    id_producto_actual = ft.Text(value="", visible=False)

    mensaje = ft.Text(value="", color=ft.Colors.GREEN_700, size=14)

    panel_editor = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Editar producto", size=18, weight=ft.FontWeight.BOLD),
                id_producto_actual,
                campo_nombre,
                campo_precio,
                campo_descripcion,
                campo_categoria,
                mensaje,
                ft.Row(
                    controls=[
                        ft.TextButton("Cancelar", on_click=lambda e: cerrar_editor(e)),
                        ft.FilledButton("Guardar", on_click=lambda e: guardar_cambios(e)),
                    ],
                    alignment=ft.MainAxisAlignment.END,
                    spacing=10,
                ),
            ],
            spacing=10,
            tight=True,
        ),
        padding=20,
        width=320,
        visible=False,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        border_radius=8,
    )

    def abrir_editor(producto_id):
        from services.api_client import obtener_producto_por_id

        try:
            producto = obtener_producto_por_id(producto_id)
        except Exception as exc:
            mensaje.value = f"No se pudo cargar el producto: {exc}"
            mensaje.color = ft.Colors.RED_700
            panel_editor.visible = True
            page.update()
            return
        if producto is None:
            mensaje.value = "Producto no encontrado"
            mensaje.color = ft.Colors.RED_700
            panel_editor.visible = True
            page.update()
            return
        id_producto_actual.value = str(producto["id"])
        campo_nombre.value = producto["nombre"]
        campo_precio.value = str(producto["precio"])
        campo_descripcion.value = producto.get("descripcion", "")
        campo_categoria.value = producto["categoria"]
        mensaje.value = ""
        panel_editor.visible = True
        page.update()

    def guardar_cambios(e):
        exito = editar_producto(
            int(id_producto_actual.value),
            campo_nombre.value,
            campo_precio.value,
            campo_descripcion.value,
            campo_categoria.value,
        )
        if exito:
            mensaje.value = "Producto actualizado correctamente"
            mensaje.color = ft.Colors.GREEN_700
            actualizar_tabla()
        else:
            mensaje.value = "Error al guardar los cambios"
            mensaje.color = ft.Colors.RED_700
        page.update()

    def cerrar_editor(e):
        panel_editor.visible = False
        mensaje.value = ""
        page.update()

    actualizar_tabla()

    return ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(
                    controls=[
                        mensaje_error,
                        ft.Text("Productos", size=24, weight=ft.FontWeight.BOLD),
                        ft.Text("Gestión del catálogo de productos", size=16, color=ft.Colors.GREY_700),
                        ft.Column(
                            controls=[tabla],
                            scroll=ft.ScrollMode.AUTO,
                            expand=True,
                        ),
                    ],
                    spacing=20,
                    expand=True,
                ),
                panel_editor,
            ],
            spacing=20,
            expand=True,
        ),
        padding=40,
        expand=True,
    )
