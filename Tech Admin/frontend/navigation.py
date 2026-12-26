import flet as ft


class NavigationItem:
    """Elemento de navegación del panel lateral."""

    def __init__(self, label, icon, view_name):
        self.label = label
        self.icon = icon
        self.view_name = view_name


def crear_navegacion(on_change):
    """Crea el panel de navegación lateral con los elementos del menú."""
    items = [
        NavigationItem("Inicio", ft.Icons.HOME, "inicio"),
        NavigationItem("Productos", ft.Icons.INVENTORY, "productos"),
        NavigationItem("Ventas", ft.Icons.ATTACH_MONEY, "ventas"),
        NavigationItem("Sucursales", ft.Icons.STORE, "sucursales"),
    ]

    rail = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=160,
        min_extended_width=200,
        group_alignment=-0.9,
        on_change=lambda e: on_change(items[e.control.selected_index].view_name),
        destinations=[
            ft.NavigationRailDestination(
                icon=item.icon,
                selected_icon=item.icon,
                label=item.label,
            )
            for item in items
        ],
    )

    return rail, items
