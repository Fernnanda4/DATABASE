import flet as ft

def LoginPage(page: ft.Page):
    # --- Barra de navegación ---
    nav_bar = ft.Row(
        controls=[
            ft.TextButton("Inicio", on_click=lambda _: page.go("/home")),
            ft.TextButton("Galería", on_click=lambda _: page.go("/galeria")),
            ft.TextButton("Servicios", on_click=lambda _: page.go("/servicios")),
            ft.TextButton("Iniciar sesión", on_click=lambda _: page.go("/")),
            ft.TextButton("Registrarse", on_click=lambda _: page.go("/registro")),
            ft.TextButton("Solicitar arriendo", on_click=lambda _: page.go("/arriendo")),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=20,
    )

    # --- Logo ---
    logo = ft.Image(
        src="../e11b6bcf-b789-42fd-916f-fcfad4c767a8.png",  # Ajusta si el logo está en otra carpeta
        width=120,
        height=120,
    )

    # --- Campos de login ---
    usuario = ft.TextField(label="Usuario", width=300)
    password = ft.TextField(label="Password", password=True, can_reveal_password=True, width=300)
    link_olvido = ft.TextButton("¿Olvidaste tu contraseña?", url="#")
    boton_iniciar = ft.ElevatedButton(
        "Iniciar",
        width=300,
        on_click=lambda _: page.go("/home")  # luego cambiará a validación con SQLite
    )

    # --- Contenedor principal ---
    content = ft.Column(
        [
            nav_bar,
            ft.Container(height=20),
            logo,
            ft.Text("MountPipe", size=26, weight=ft.FontWeight.BOLD),
            usuario,
            password,
            link_olvido,
            boton_iniciar
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=15,
    )

    return ft.View("/", controls=[content])
