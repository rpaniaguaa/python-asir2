'''
Crea una programa que demane a l'usuari un nombre enter i mostre per 
pantalla si el nombre introduït és una potència de 2 o no.
'''

def is_power_2(num,divisor=2):
    if num <= 1:
        return False
    
    while num % divisor == 0:
        num //= divisor
           
    return num == 1


num = int(input())
print(is_power_2(num))