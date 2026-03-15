'''
Crea un programa que demane a l'usuari el preu d'un producte i el percentatge de descompte, 
i mostre el preu final després d'aplicar el descompte.
'''

precio = float(input("Introduce el precio: "))
porcentaje = int(input("Introduce el porcentaje: "))

descuento = (precio-((precio*porcentaje)/100))

print(f"Total descuento: {descuento} €")