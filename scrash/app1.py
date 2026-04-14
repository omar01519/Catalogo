import flet as ft
from db.db import Db

BaseDato = Db()
product = BaseDato.select("SELECT * FROM producto")
tipo = BaseDato.select("SELECT * FROM articulo")


#para recuperar la imagen de la base de dato y ponerlo en el archivo para mostrarlo>
def img(dato, nombre, id):
    imag_name = f"{nombre}{id}.jpg"
    with open(imag_name, "wb") as f:
        f.write(dato)
    return imag_name



# clase plantilla para la imagen
class articulo(ft.Container):
    def __init__(self, datos, visibilidad):
        super().__init__()
        #self.view = ft.Column()
        self.Id, self.producto, self.descripcion, self.tipo_articulo_id, self.vendedor, photo = datos
        image_source = img(photo, self.Id, self.producto)
        self.col= {"sm":12, "md":6, "lg":3}
        self.padding = 5
        self.bgcolor = ft.Colors.GREY
        self.ink = True
        self.border_radius = ft.border_radius.all(8)
        self.visible = visibilidad
                
        def action(e):
            pass
        self.content = ft.Column([
            ft.Image(
                src= image_source,
                width=300, 
                height=300,
                #fit=ft.ImageFit.NONE,
                repeat=ft.ImageRepeat.NO_REPEAT,
                border_radius=ft.border_radius.all(10),
            ),
            ft.Text(f"{self.Id}  {self.producto}"),
            ft.Text(self.descripcion),
        ],)
        
        
    def invisibilidad(self, valor):
        if 0 == valor == self.tipo_articulo_id:
            self.visible = True
        else:
            self.visible = False

    
        
        
class contenido(ft.Column):
    def __init__(self,visivilidad):
        super().__init__()
                
        self.view = ft.ResponsiveRow()

        for i in product:
            self.view.controls.append(articulo(i, visivilidad))

        

        
def main(page:ft.Page):
    page.title = "Multiventanas"
    page.appbar = ft.AppBar(title=ft.Text("Productos"))
    #page.scroll = True
    img = ft.Image(src="", width=300, height=300)  
    binaria = {"data": None}
    visibilidad = 0
    mercancia = contenido(visibilidad)
    
    
   
        
    def handle_change(e):
        tab = e.control.selected_index
        
        mercancia.visible =False
        
            
    nav_but=ft.Tabs(
            selected_index=0,
            on_change= handle_change,
            tabs=[ft.Tab(text="all")] + [ft.Tab(text=i[1]) for i in tipo],
        )

        
        
     
    # Función que se ejecuta cuando el usuario selecciona una imagen
    def file_selected(e: ft.FilePickerResultEvent):
        if e.files:
            img.src = e.files[0].path  # Cargar imagen desde el archivo
            ruta= e.files[0].path
            page.update()  # Actualizar la pantalla
            #print(ruta)
            
            with open(ruta, "rb") as f:
                
                binaria["data"] = f.read()
                #print(binaria["data"])
            
            if img:
                sql = "INSERT INTO producto (producto, descripcion, tipo_articulo_id, vendedor, photo) VALUES (%s, %s, %s, %s, %s)"
                val = ("Ozuna", "Venta de valor", 3, "1234567890", binaria["data"])
                BaseDato.insert(sql, val)
    # Crear el selector de archivos
    picker = ft.FilePicker(on_result=file_selected)
    page.overlay.append(picker)  # Requerido para que funcione
    boton_picker = ft.ElevatedButton("Seleccionar imagen", on_click=lambda _: picker.pick_files())
    
    
    
    #todo el contenido
    toshow = ft.Column(    
        controls=[
            nav_but,
            boton_picker,
            img, 
            ft.ResponsiveRow(
            #mercancia.view
            controls=[articulo(i) for i in product]
            )
        ]
    )

    page.add(toshow)
ft.app(main) 