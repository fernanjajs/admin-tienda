import flet as ft


def crear_vista_inicio():
    """Crea la vista de inicio del panel administrativo."""
    return ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Bienvenido a Tech Admin", size=24, weight=ft.FontWeight.BOLD),
                ft.Text(
                    "Panel administrativo de Tech Store. Selecciona una sección del menú lateral para comenzar.",
                    size=16,
                    color=ft.Colors.GREY_700,
                ),
            ],
            spacing=20,
        ),
        padding=40,
        expand=True,
    )
