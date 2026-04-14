import flet as ft
from webapp import main
from db.db import *



class upload_merca():
    def __init__(self, page):
        super().__init__()
        self.page =page
        self.botonPlusMerca = None
        
        self.dropdown = None
        self.describe_prod = ft.TextField(label="Descripcion")
        
        self.binaria = {"data": None}
        self.img = ft.Image(src="", width=300, height=300)
        self.upload_pic = ft.ElevatedButton("Seleccionar imagen", on_click=lambda _: self.picker.pick_files())
        self.picker = ft.FilePicker(on_result=self.file_selected)
        self.page.overlay.append(self.picker)  # Requerido para que funcione
        
        
        self.tipo_merca = ft.DropdownM2(
            width=100,
             hint_text="Choose your favourite color?",
             
            options=[
                
                ft.dropdownm2.Option(i[1]) for i in tipo # type: ignore
            ],
        )
        
        
        self.dialog_Merca  = ft.AlertDialog(
            title= "Subir Merca",
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[    
                    self.tipo_merca,
                    self.describe_prod,
                    ft.TextField(label="articulo"),
                    self.upload_pic,
                    ft.Button(text="Guardar", on_click= self.guardar),
                    
                ]
            )
        )
        
        
        self.page.floating_action_button = ft.FloatingActionButton(
        icon=ft.Icons.ADD, on_click = lambda dialogo: self.page.open(self.dialog_Merca), bgcolor=ft.Colors.GREEN
        )
        
        self.page.floating_action_button.visible=False
                
    def file_selected(self, e):
        if e.files:
            self.img.src = e.files[0].path  # Cargar imagen desde el archivo
            ruta= e.files[0].path
            self.page.update()  # Actualizar la pantalla
            #print(ruta)
            
            with open(ruta, "rb") as f:
                self.binaria["data"] = f.read() # type: ignore
                #print(binaria["data"])
                        
    def guardar(self, e):
        if self.img:
                sql = "INSERT INTO producto (producto, descripcion, tipo_articulo_id, vendedor, photo) VALUES (%s, %s, %s, %s, %s)"
                val = ("Ozuna", "Venta de valor", 2, "1234567890", self.binaria["data"])
                BaseDato.insert(sql, val)
       