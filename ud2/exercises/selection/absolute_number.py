"""
Crea un programa que retorne el valor absolut del nombre que introduisca l'usuari.
"""
import math 
def get_absolut_number(num):
    if num < 0:
        num = -num
        return num


num = int(input("Introduce un número: "))
print(get_absolut_number(num))
