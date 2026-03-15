#Crea un programa que demane a l'usuari un nombre enter 
# i mostre si aquest nombre és parell o imparell.

num = int(input("Introduce un número: "))
es_par = (num % 2) == 0
print(es_par)