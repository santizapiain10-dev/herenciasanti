from clases.personas import Persona

class Profesor(Persona):
    def __init__(self):
        super().__init__()
        
    def leerDatosProfesor(self):
       self.clave = input("clave: ")
       
    def mostrarDatosProfesor(self):
        print(self.clave)