import flet as ft

def ServiciosPage(page: ft.Page):
    return ft.View("/servicios", controls=[
        ft.Text("Servicios disponibles", size=24, weight=ft.FontWeight.BOLD),
        ft.Text("Aquí puedes ver los servicios que ofrece MountPipe."),
        ft.ElevatedButton("Volver al inicio", on_click=lambda _: page.go("/home"))
    ])
