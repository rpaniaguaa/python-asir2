'''
Crear una clase “Persona” que sea la clase padre de otra clase “Estudiante”. Por tanto:
En la clase “Persona” su método __init__() debe de estar preparado para recibir nombre y apellido. 
Además, esta clase , debe tener un método para mostrar nombre_completo() el cual debe mostrar el nombre acompañado del apellido.
La otra clase “Estudiante”, debe de poder heredar de “Persona”, y además recibir los argumentos nombre y 
edad. También la clase “Estudiante”, recibe el valor “carrera”, y además contar con un método mostrar_carrera(). 
Las dos clases son obligatorias.
'''
class Persona:
    def __init__(self,nombre,appellido1):
        self.nombre = nombre
        self.apellido1 = appellido1
    def nombre_completo(self):
        print(f'Nombre: {self.nombre}\nApellido: {self.apellido1}')

class Estudiante(Persona):
    def __init__(self,nombre,appellido1,carrera):
        super().__init__(nombre,appellido1)
        self.carrera = carrera


    def mostrar_carrera(self):
        print(f"Carrera: {self.carrera}")


estudiante1 = Estudiante('Carlos','Galán','ASIR')

estudiante1.mostrar_carrera()
estudiante1.nombre_completo()