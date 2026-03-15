'''
Crea un programa que demane a l'usuari un nombre enter 
i mostre si aquest nombre està dins del rang de segons d'un minut (0-59).

num = int(input("Introduce un número: "))
is_in_min_range=True

if num < 0 or num > 59:
    is_in_min_range=False

print(is_in_min_range)

'''
num = int(input("Introduce un número: "))
is_in_range = num >= 0 and num <= 59
print(is_in_range) 
