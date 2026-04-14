import flet as ft
from db.db import Db
import base64

"SELECT * FROM producto"
BaseDato = Db()
product = BaseDato.select("SELECT * FROM producto")
tipo = BaseDato.select("SELECT * FROM articulo")
Vendedor = BaseDato.select("SELECT * FROM Vendedor")


#+++++++++++++++++++++++++++++++++++++++++++++++++++++++ 
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++

# clase plantilla para la imagen
class articulo(ft.Container):
    def __init__(self, datos):
        super().__init__()
        #self.view = ft.Column()
        
        self.Id, self.producto, self.descripcion, self.tipo_articulo_id, self.vendedor, self.photo = datos
        image_source = self.img(datos[5], self.Id, self.producto)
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
                src=  image_source,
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
  
    '''
    def img(self, dato, nombre, id):
        #import base64
        #print(dato)
        encoded = base64.b64encode(dato).decode("utf-8")
        return f"data:image/jpeg;base64,{encoded}"
    '''
        
    
    def img(self, imgbin, nombre, id):
        imag_name = f"imagenes/{nombre}{id}.jpg"
        #print(type(imgbin), imgbin is None)
        
        if imgbin:
            with open(imag_name, "wb") as f:
                f.write(imgbin)
        return imag_name
    
 
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++ 
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++      
    
class log_in():
    def __init__(self,page ):
        super().__init__()
        self.page = page
        self.logged = False
        self.Usuario= ft.TextField(label="Nombre de usuario")
        self.Contraseña = ft.TextField(label="Contraseña")
        
        self.botonOnBar =ft.FilledButton(text="log me in", 
                                    icon=ft.Icons.LOGIN, 
                                    on_click=lambda dialogo: self.page.open(self.log_dialog), 
                                    bgcolor=ft.Colors.GREEN)
        
        self.log_dialog  = ft.AlertDialog(
            title= "Log In",
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[    
                    self.Usuario,
                    self.Contraseña,
                    ft.Button(text="Log In", on_click=self.boton_log_in),
                ]
            )
        )
    
    
    def boton_log_in(self, e):
        for i in Vendedor:
            if self.Usuario.value == i[0] and self.Contraseña.value == i[2]: 
                self.botonOnBar.bgcolor = ft.Colors.RED
                self.botonOnBar.text = "Log Out"
                self.botonOnBar.on_click = self.log_out
                self.botonOnBar.icon= ft.Icons.LOGOUT
                self.logged = True
                print(True)
                self.page.close(self.log_dialog)
                self.page.update()
                self.page.floating_action_button.visible=True
                self.page.update()
            else:
                self.logged = False
                print(False)
                
                
    def log_out(self, e):
        self.botonOnBar.bgcolor = ft.Colors.GREEN
        self.botonOnBar.text = "Log me in"
        self.botonOnBar.on_click = lambda dialogo: self.page.open(self.log_dialog)
        self.botonOnBar.icon= ft.Icons.LOGOUT
        self.page.floating_action_button.visible=False
        print("Funciona")
        self.page.update()
        
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++ 
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++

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
                ft.dropdownm2.Option(i[1]) for i in tipo
            ],
        )
        
        
        self.dialog_Merca  = ft.AlertDialog(
            title= "Subir Merca",
            content=ft.Column(
                alignment=ft.alignment.center,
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
                self.binaria["data"] = f.read()
                #print(binaria["data"])
                        
    def guardar(self, e):
        if self.img:
                sql = "INSERT INTO producto (producto, descripcion, tipo_articulo_id, vendedor, photo) VALUES (%s, %s, %s, %s, %s)"
                val = ("Ozuna", "Venta de valor", 2, "1234567890", self.binaria["data"])
                BaseDato.insert(sql, val)
       
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++ 
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#+++++++++++++++++++++++++++++++++++++++++++++++++++++++
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    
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
    
    page.scroll = True
    contenido = ft.ResponsiveRow()
    for i in product:
        item = articulo(i)    
        contenido.controls.append(item)
       
    def handle_change(e):
        tab = e.control.selected_index
        print(tab)
        for item in contenido.controls:
            if item.tipo_articulo_id == tab or tab ==0:
                #item.bgcolor = ft.Colors.BLACK
                item.visible = True
            else:
                item.visible = False
                        
        contenido.update()
        #page.update()
        
    nav_but=ft.Tabs(
            selected_index=0,
            on_change= handle_change,
            tabs=[ft.Tab(text="all")] + [ft.Tab(text=i[1]) for i in tipo],
        )
    page.update()
    page.add(nav_but, contenido)

ft.app(target=main)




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