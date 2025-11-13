import flet as ft

def GaleriaPage(page: ft.Page):
    return ft.View("/galeria", controls=[
        ft.Text("Galería de maquinaria", size=24, weight=ft.FontWeight.BOLD),
        ft.ElevatedButton("Volver al inicio", on_click=lambda _: page.go("/home"))
    ])
