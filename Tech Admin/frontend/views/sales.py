import flet as ft


def crear_vista_ventas():
    """Crea la vista de ventas (pendiente de implementación)."""
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Ventas", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Esta sección está pendiente de implementación.", size=16, color=ft.Colors.GREY_700),
            ],
            spacing=20,
        ),
        padding=40,
        expand=True,
    )
