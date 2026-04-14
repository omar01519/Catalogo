import mysql.connector



class Db:
    def __init__(self):
        #super().__init__()
        self.articulo= None
        self.catalogo= None           
        self.producto= None            
        self.talla= None
        self.vendedor= None
        
        self.conexion = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="catalogo",
            use_unicode=True,
        )
        self.cursor = self.conexion.cursor()
    
    
    
    
    
    
    
    def select(self, comando):
        self.cursor.execute(comando)
        #return self.cursor.fetchone()
        return self.cursor.fetchall()
        
    def insert(self, nombre, apellido):
        self.cursor.execute(nombre, apellido)
        #print(nombre, apellido)
        self.conexion.commit()
        
        
"SELECT * FROM producto"
BaseDato  = Db()
product = BaseDato.select("SELECT * FROM producto")
tipo = BaseDato.select("SELECT * FROM articulo")
Vendedor = BaseDato.select("SELECT * FROM Vendedor")
    

'''
BaseDato = Db()
product = BaseDato.select("SELECT * FROM producto")
    
for nombre in product:
    print(nombre)
'''