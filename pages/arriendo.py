import flet as ft

def ArriendoPage(page: ft.Page):
    return ft.View(
        route="/arriendo",
        controls=[
            ft.Container(
                expand=True,
                content=ft.Column(
                    [
                        ft.Text("Página de Arriendos", size=24, weight=ft.FontWeight.BOLD),
                        ft.TextButton("Volver al login", on_click=lambda e: page.go("/login")),
                    ],
                    spacing=12
                )
            )
        ]
    )
