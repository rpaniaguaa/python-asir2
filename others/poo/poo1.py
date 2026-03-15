class Estudiante:
    def __init__(self,nombre,nota):
        self.nombre = nombre
        self._nota = nota #self._nota: Atributo protegido, usar solo dentro de la clase
        #self.__nota: Atributo privado,(name mangling) evita que puedas acceder fácilmente a la variable desde fuera

    @property #Getter: lee los datos
    def nota(self):
        return self._nota
    
    @nota.setter #setter valida el nuevo valor de los datos
    def nota(self,new_nota):
        if new_nota >=0 and new_nota <= 10:
            self._nota = new_nota
        else:
            print(f"Nota no válida [0-10]")

alumno = Estudiante('Marc',5)
#alumno.nota = -3 setter no permite el cambio
#alumno.nota = 7  aquí si cambio
if  alumno.nota > 10 or alumno.nota < 0:
    print("Error: Nota no válida")
else: 
    print(f"Alumno:{alumno.nombre}\nNota:{alumno.nota}")
#alumno.nota = 33 # Salta el mensaje de nota no válida


'''
El setter protege el valor cada vez que alguien intenta cambiarlo. Sirve para:

    ✅ Validar que el nuevo valor es correcto (ej. entre 0 y 10).

    🚫 Rechazar valores incorrectos (no deja que contaminen tu objeto).

    🔐 Encapsular la lógica (nadie puede cambiar el dato sin pasar por tu validación).
'''
'''
El getter permite leer el objeto para controlar el acceso de lectura a un atributo.
 ¿Para qué sirve?

    ✅ Controlar o proteger el acceso a atributos.

    🔍 Calcular un valor cuando lo lees.

    🔐 Ocultar detalles internos del objeto (encapsulamiento).

    🚫 Prevenir lectura directa de un atributo privado o sensible.
'''