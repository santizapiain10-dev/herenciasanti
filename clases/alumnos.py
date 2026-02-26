from clases.personas import Persona

class Alumno(Persona):
    def __init__(self):
        super().__init__()
        self.cuenta = ""
        
    def leerDatosAlumno(self):
        self.cuenta = input("cuenta: ")
    def mostrarDatosAlumno(self):
        print(self.cuenta)
        