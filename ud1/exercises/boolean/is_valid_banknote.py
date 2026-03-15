'''
Crea un programa que demane a l'usuari un nombre enter 
i mostre si aquest nombre és un bitllet vàlid.

billetes = [5,10,20,50,100,200,500]

es_valido = True

num = int(input("Introduce un número: "))

if num not in billetes:
    es_valido=False

print(es_valido)
'''
num = int(input("Introduce un número: "))

is_valid = num == 5\
    or num == 10\
    or num == 20\
    or num == 50\
    or num == 100\
    or num == 200\
    or num == 500

print(is_valid)