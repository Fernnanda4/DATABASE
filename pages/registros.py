import flet as ft

def RegistroPage(page: ft.Page):
    return ft.View("/registro", controls=[
        ft.Text("Registro de nuevos clientes", size=24, weight=ft.FontWeight.BOLD),
        ft.Text("Aquí podrás registrar nuevos clientes en el sistema."),
        ft.ElevatedButton("Volver al inicio", on_click=lambda _: page.go("/home"))
    ])
