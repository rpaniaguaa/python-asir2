'''
Crea un programa que demane a l'usuari les longituds dels tres costats d'un triangle 
i mostre si és possible formar un triangle amb aquests costats.

El programa mostrarà True si és possible formar un triangle o False en cas contrari.
'''

lado1 = float(input("Introduce el primer lado del triangulo: "))
lado2 = float(input("Introduce el segundo lado del triangulo: "))
lado3 = float(input("Introduce el tercer lado del triangulo: "))

es_triangulo = ((lado1+lado2) > lado3) and ((lado1+lado3) > lado2) and ((lado2 + lado3) > lado1)


print(es_triangulo)