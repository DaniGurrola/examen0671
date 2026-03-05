import flet as ft

def main(page: ft.Page):
    page.title = "Registro de participantes"
    page.padding = 30
    weight=ft.FontWeight.BOLD,
    text_align=ft.TextAlign.CENTER,
    page.scroll = ft.ScrollMode.AUTO
    
    titulo = ft.Text(
        "Registro de participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.PINK
    )
    
    nombre_participante = ft.TextField(
        label="Nombre completo",
    )
    
    correo = ft.TextField(
        label="Correo electronico",
    )
    
    taller_intereses = ft.Dropdown(
        label="Taller de intereses",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas"),
        ],
    )

    metodo_pago = ft.RadioGroup(
        content=ft.Row([
            ft.Radio(value="Pago completo", label="Pago completo"),
            ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
        ]),
        value="Pago completo"
    )

    requerimentos = ft.Checkbox(
        label="Requiere computadora portátil",
        value=False
    )

    experiencia = ft.Slider(
        min=1,
        max=5,
        divisions=5,
        label="{value} nivel",
        value=1
    )
    
    fichas = ft.ListView(
        expand=True,
        spacing=10,
        auto_scroll=True
    )

    resumen_texto = ft.Text("", weight=ft.FontWeight.BOLD)

    fecha_evento = ft.Text("")

    def ficha_participante(e):
        if nombre_participante.value.strip() == "":
            correo.value.strip() == ""
            resumen_texto.color = ft.Colors.PINK
        else:
            resumen_texto.value = ""
            
    def guardar_ficha(e):
            resumen_texto.value = f"""
            Participante: {nombre_participante.value}
            Correo: {correo.value}
            Taller: {taller_intereses.value}
            Pago: {metodo_pago.value}
            Requiere computadora portatil: {"Sí" if requerimentos.value else "No"}
            Nivel: {experiencia.value}
            """
            resumen_texto.color = ft.Colors.PINK

    page.update()

    boton_guardar = ft.Button(
        "Mostrar ficha del participante",
        on_click=guardar_ficha
    )


    formulario = ft.Column(
        controls=[
            titulo,
            nombre_participante,
            correo,
            taller_intereses,
            ft.Text("Modalidad de pago:", weight=ft.FontWeight.BOLD),
            metodo_pago,
            requerimentos,
            ft.Text("Nivel de experiencia:", weight=ft.FontWeight.BOLD),
            experiencia,
            boton_guardar,
            ft.Divider(),
            resumen_texto,
        ],
    )

    page.add(formulario)

ft.app(target=main)