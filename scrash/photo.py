import flet as ft


def main(page : ft.Page):
    page.title = ft.Text("try")
    page.appbar = ft.AppBar(title=ft.Text("Productos"))
    
    
    binaria = None
    ruta = None
    
    
    # buscar la ruta del archivo
    def on_file_selected(e: ft.FilePickerResultEvent):
        if e.files:
            ruta =  e.files[0].path
            print(ruta)
            
        with open(ruta, "rb") as f:
            binaria = f.read()
            print(binaria)
    
    intento = ft.Text(ruta)
    
     # Crear el selector de archivos
    picker = ft.FilePicker(on_result=on_file_selected)
    page.overlay.append(picker)  # Requerido para que funcione
    
    # Botón para abrir el selector
    boton = ft.ElevatedButton("Seleccionar imagen", on_click=lambda _: picker.pick_files())
    
    
    
    page.add(intento, boton)
    
    
ft.app(main)
