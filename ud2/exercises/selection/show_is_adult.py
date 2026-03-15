#Crea un programa que demane a l'usuari la seua edat i 
#mostre el següents missatge en cas que siga major d'edat o no.

def is_adult(edad):
    return edad >= 18

edad = int(input("Introduce tu edad: "))

if is_adult(edad):
    print("Eres mayor de edad")
else:
    print("No eres mayor de edad")