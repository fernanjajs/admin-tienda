import flet as ft


def crear_vista_sucursales():
    """Crea la vista de sucursales (pendiente de implementación)."""
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Sucursales", size=24, weight=ft.FontWeight.BOLD),
                ft.Text("Esta sección está pendiente de implementación.", size=16, color=ft.Colors.GREY_700),
            ],
            spacing=20,
        ),
        padding=40,
        expand=True,
    )
