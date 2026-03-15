'''
Crea un programa que demane a l'usuari dos nombres enters 
i mostre si el primer nombre és divisible pel segon.
'''

num1= int(input("Introduce un número: "))
num2= int(input("Introduce otro un número: "))

es_divisible=(num1 % num2) == 0

print(es_divisible)