import flet as ft
from webapp import main
from db import *
import base64


class articulo(ft.Container):
    def __init__(self, datos):
        super().__init__()
        #self.view = ft.Column()
        
        self.Id, self.producto, self.descripcion, self.tipo_articulo_id, self.vendedor, self.photo = datos
        image_source = self.img(self.photo, self.Id, self.producto)
        self.col= {"xs":12, "sm":6, "md":4, "lg":3}
        self.padding = 5
        self.margin = 20
        
        #self.width = 50
        #self.height = 350
    
        self.bgcolor = ft.Colors.GREY_700
        self.ink = True
        self.on_click =self.action
        self.border_radius = ft.border_radius.all(8) 
        self.content = ft.Column(
    [
        # Imagen con bordes redondeados
        ft.Container(
            content=ft.Image(
                src=image_source,
                width=400,
                height=250,
                fit=ft.ImageFit.COVER,
                repeat=ft.ImageRepeat.NO_REPEAT,
                border_radius=ft.border_radius.all(10),
            ),
            border_radius=10,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=8,
                color=ft.Colors.with_opacity(0.25, ft.Colors.BLACK),
            ),
        ),

        # Nombre o título
        ft.Text(
            f"{datos[1]}  {datos[2]}",
            size=18,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE_GREY_900,
            text_align=ft.TextAlign.CENTER,
        ),

        # Descripción o información adicional
        ft.Text(
            datos[3],
            size=14,
            color=ft.Colors.BLUE_GREY_600,
            text_align=ft.TextAlign.CENTER,
        ),
    ],
    alignment=ft.MainAxisAlignment.CENTER,
    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    spacing=10,
)

    
    def action(self, e):
            pass
  

    def img(self, dato, nombre, id):
        
        #print(dato)
        encoded = base64.b64encode(dato).decode("utf-8")
        return f"data:image/jpeg;base64,{encoded}"
    
        
    '''
    def img(self, dato, nombre, id):
        imag_name = f"imagenes/{nombre}{id}.jpg"
        with open(imag_name, "wb") as f:
            f.write(dato)
        return imag_name
    '''