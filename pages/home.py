import flet as ft

def HomePage(page: ft.Page):
    return ft.View("/home", controls=[
        ft.Text("Página de inicio - MountPipe", size=24),
        ft.ElevatedButton("Volver al login", on_click=lambda _: page.go("/"))
    ])
