'''
Crea un programa que demane a l'usuari un nombre enter 
i mostre si aquest any és un any de traspàs.
'''
anyo = int(input("Introduce un año: "))
es_bisiesto = (anyo % 4) == 0 and ((anyo % 100) != 0 or (anyo % 400) == 0)
print(es_bisiesto)