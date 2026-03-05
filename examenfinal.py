import flet as ft

def main(page: ft.Page):
    page.title = "Examen Final - Registro de Participantes"
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO
 
    titulo = ft.Text(
        "Registro de Participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    nombre = ft.TextField(label="Nombre completo")
    correo = ft.TextField(label="Correo electrónico")
    
    taller = ft.Dropdown(
        label="Taller de interés",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Análisis de Datos con Pandas")
        ]
    )

    pago = ft.RadioGroup(
        value="Pago completo",
        content=ft.Column([
            ft.Radio(value="Pago completo", label="Pago completo"),
            ft.Radio(value="Pago por cuotas", label="Pago por cuotas")
        ])
    )
    
    texto_pago = ft.Text("Modalidad de pago:")

    verificacion = ft.Checkbox(label="Requiere computadora portátil", value=False)

    nivel_texto = ft.Text("Nivel: 1")

    def cambiar_slider(e):
        nivel_texto.value = f"Nivel: {int(slider.value)}"
        page.update()

    slider = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        value=1,
        on_change=cambiar_slider
    )

 
    resumen = ft.Text(
        size=16,
        color=ft.Colors.BLUE_900,
        selectable=True
    )

    def mostrar(e):

        necesita = "Sí" if verificacion.value else "No"

        texto = f""" FICHA DEL PARTICIPANTE 

Nombre: {nombre.value}

Email: {correo.value}

Taller: {taller.value}

Pago: {pago.value}

Requiere Portátil: {necesita}

Nivel de Experiencia: {int(slider.value)}

    Gracias por su registro """

        resumen.value = texto
        page.update()

    boton = ft.ElevatedButton(
        "Mostrar Ficha del Participante",
        bgcolor=ft.Colors.BLUE_400,
        on_click=mostrar
    )

    fila_boton = ft.Row(
        [boton],
        alignment=ft.MainAxisAlignment.CENTER
    )

    contenido = ft.Column(
        [
            titulo,
            nombre,
            correo,
            taller,
            texto_pago,
            pago,
            verificacion,
            nivel_texto,
            slider,
            fila_boton,
            resumen
        ],
        spacing=15
    )

    page.add(contenido)

ft.app(target=main)