'''
Crea un programa que compare dues pizzes, una redona i una rectangular, 
i determine quina de les dues és més rentable.

L'usuari ha de proporcionar:

    El preu i el diàmetre de la pizza redona (en centímetres).
    El preu, l'amplària i la llargària de la pizza rectangular (en centímetres).

El programa mostrarà True si la pizza redona és més rentable o False en cas contrari.
'''
import math
#Pizza redonda
es_pizza_redonda_rentable=True

precio_pizza_redonda = float(input("Introduce el precio de la pizza redonda: "))
diametro_pizza_redonda = float(input("Introduce el diametro de la pizza redonda (cm): "))

radio_pizza_redonda = diametro_pizza_redonda/2
area = math.pi *(radio_pizza_redonda**2)
resultado_pizza_redonda = precio_pizza_redonda/area #Coste por cm2 de la pizza

#Pizza rectangular
print()
precio_pizza_rectangular = float(input("Introduce el precio de la pizza rectangular: "))
anchura_pizza_rectangular = float(input("Introduce la anchura (cm): "))
altura_pizza_rectangular = float(input("Introduce la altura (cm): "))

area_pizza_rectangular = altura_pizza_rectangular * anchura_pizza_rectangular
resultado_pizza_rectangular = precio_pizza_rectangular/area

if resultado_pizza_rectangular < resultado_pizza_redonda:
    es_pizza_redonda_rentable = False


print(es_pizza_redonda_rentable)