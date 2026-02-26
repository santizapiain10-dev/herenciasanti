class Persona(object):
    
    def __init__(self):
        self.nombres = ""
        self.apellidos = ""
        
    def leerDatosPersona(self):
        self.nombres = input("Ingrese nombre: ")
        self.apellidos = input("Ingrese apellidos: ")
    
    def mostrarDatosPersona(self):
        print(self.nombres, self.apellidos)