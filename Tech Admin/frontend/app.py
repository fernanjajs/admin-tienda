import flet as ft
from frontend.navigation import crear_navegacion
from frontend.views.home import crear_vista_inicio
from frontend.views.products import crear_vista_productos
from frontend.views.sales import crear_vista_ventas
from frontend.views.branches import crear_vista_sucursales


class TechAdminApp:
    """Aplicación administrativa de Tech Store."""

    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Tech Admin"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.padding = 0
        self.page.spacing = 0

        self.rail, self.items = crear_navegacion(self.cambiar_vista)
        self.contenido_actual = crear_vista_inicio()
        self.page.dialog = None

    def cambiar_vista(self, nombre_vista):
        """Cambia el contenido principal según la sección seleccionada."""
        if nombre_vista == "inicio":
            self.contenido_actual = crear_vista_inicio()
        elif nombre_vista == "productos":
            self.contenido_actual = crear_vista_productos(self.page)
        elif nombre_vista == "ventas":
            self.contenido_actual = crear_vista_ventas()
        elif nombre_vista == "sucursales":
            self.contenido_actual = crear_vista_sucursales()
        else:
            self.contenido_actual = crear_vista_inicio()

        self.page.clean()
        self.page.add(self._construir_layout())

    def _construir_layout(self):
        """Construye el layout principal con navegación lateral y contenido."""
        return ft.Row(
            controls=[
                self.rail,
                ft.VerticalDivider(width=1),
                ft.Container(
                    content=self.contenido_actual,
                    expand=True,
                ),
            ],
            expand=True,
            spacing=0,
        )

    def build(self):
        """Construye y muestra la interfaz inicial."""
        self.page.add(self._construir_layout())
