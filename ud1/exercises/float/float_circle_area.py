#Crea un programa que demane a l'usuari el radi d'un cercle i mostre 
# l'àrea del cercle.
import math 
radio = float(input("Introduce el radio de la circunferencia: "))

area = math.pi*(radio**2)

print(f"El área es: {round(area,2)}")