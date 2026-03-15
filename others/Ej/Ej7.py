'''
Desarrollar un programa que cargue los datos de un triángulo. 
Implementar una clase con los métodos para inicializar los atributos, imprimir el valor del lado con un 
tamaño mayor y el tipo de triángulo que es (equilátero, isósceles o escaleno).
'''
class Triangulo:
    def __init__(self,s1,s2,s3):
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3
    
    def tipo(self):
        if self.s1 == self.s2 and self.s1 == self.s3:
            return 'equilátero'
        elif self.s1 == self.s2 and self.s1 != self.s3 or self.s2 == self.s3:
            return 'escaleno'
        elif self.s1 != self.s2 and self.s1 != self.s3:
            return 'isósceles'

    def max_side(self):
        sides = [self.s1,self.s2,self.s3]
        max=sides[0]
        for side in range(len(sides)):
            if side > max:
                max = sides[side]
        return max 
    
s1 = int(input("Introduce el primer lado: "))
s2 = int(input("Introduce el segundo lado: "))
s3 = int(input("Introduce el tercer lado: "))

tri = Triangulo(s1,s2,s3)

if tri.tipo() == 'equilátero':
    print(f"El triángulo es {tri.tipo()}")
else:
    print(f"El triángulo es {tri.tipo()} y el lado más grande mide {tri.max_side()}cm")