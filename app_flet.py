import flet as ft
from pages.Login import LoginPage
from pages.home import HomePage
from pages.galeria import GaleriaPage
from pages.servicio import ServiciosPage
from pages.registros import RegistroPage
from pages.arriendo import ArriendoPage

def main(page: ft.Page):
    page.title = "MountPipe - Arriendo de Maquinaria"
    page.bgcolor = ft.Colors.WHITE
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.START

    def route_change(route):
        page.views.clear()

        routes = {
            "/": LoginPage,
            "/home": HomePage,
            "/galeria": GaleriaPage,
            "/servicios": ServiciosPage,
            "/registro": RegistroPage,
            "/arriendo": ArriendoPage
        }

        view = routes.get(page.route, LoginPage)
        page.views.append(view(page))
        page.update()

    page.on_route_change = route_change
    page.go("/")

ft.app(target=main)
