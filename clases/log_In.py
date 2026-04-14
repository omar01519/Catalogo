import flet as ft
from webapp import main
from db.db import *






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
        #i :str = ""
        #valor = self.Usuario.value
        user = ""
        pwd = ""
        
        
    
        for i in Vendedor:
            
            if self.Usuario.value == i[0] and self.Contraseña.value == i[2]:  # type: ignore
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
        