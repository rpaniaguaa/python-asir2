#Crea un programa que demane a l'usuari dos nombre enters i mostre el valor més gran.

def max(a,b):
    if a > b:
        return a
    else:
        return b
    
num1 = int(input("Introduce un número: "))
num2 = int(input("Introduce otro número: "))

resultado = max(num1,num2)
print(f"El mayor de los dos números es: {resultado}")