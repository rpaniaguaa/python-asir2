'''
Escriu un programa que retorne el factorial d'un nombre.
'''

def factorial(num):
    resultado = 1
    for i in range(1,num+1):
        resultado*=i
    return resultado
        


num = int(input("Introduce un número: "))
print(factorial(num))