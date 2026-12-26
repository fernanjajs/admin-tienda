import flet as ft
from frontend.app import TechAdminApp


def main(page: ft.Page):
    app = TechAdminApp(page)
    app.build()


if __name__ == "__main__":
    ft.run(main, view=ft.AppView.FLET_APP)
