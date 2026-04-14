import flet as ft
from db.db import *
import base64

from clases.plantilla_articulo import articulo
from clases.log_In import log_in
from clases.agregar_mercancia import upload_merca






def main(page: ft.Page):
    #BaseDato = Db()
    #product = BaseDato.select("SELECT * FROM producto")
    
    log_In = log_in(page)
    subirMerca = upload_merca(page)

    page.bgcolor = ft.Colors.BLACK87

    page.appbar = ft.AppBar(
        title=ft.Text("Catalogo"),
        
        actions=[
            ft.Row(         
                controls=[
                    log_In.botonOnBar
                ]
            )   
        ]   
    )
    
    page.scroll = True # type: ignore
    contenido = ft.ResponsiveRow()
    
    for i in product:
        item = articulo(i)    
        contenido.controls.append(item)
    
    
       
    def handle_change(e):
        tab = e.control.selected_index
        print(tab)
        for item in contenido.controls:
            if item.tipo_articulo_id == tab or tab ==0: # type: ignore
                #item.bgcolor = ft.Colors.BLACK
                item.visible = True
            else:
                item.visible = False
                        
        contenido.update()
        #page.update()
        
    nav_but=ft.Tabs(
            selected_index=0,
            on_change= handle_change,
            tabs=[ft.Tab(text="all")] + [ft.Tab(text=i[1]) for i in tipo], # type: ignore
        )
    page.update()
    page.add(nav_but, contenido)

ft.app(target=main, assets_dir="imagenes", view=ft.AppView.WEB_BROWSER)




"""
self.content = ft.Column([
            ft.Image(
                src= image_source,
                width=400, 
                height=250,
                #fit=ft.ImageFit.NONE,
                repeat=ft.ImageRepeat.NO_REPEAT,
                border_radius=ft.border_radius.all(10),   
            ),
            ft.Text(f"{datos[1]}  {datos[2]}"),
            ft.Text(datos[3]),
        ],
        alignment= ft.alignment.center
        )  
"""