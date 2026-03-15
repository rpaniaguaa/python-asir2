'''
Crea un programa que trobe l'element d'una llista d'enters 
més proper a la mitjana dels seus elements.
'''
from list_utils import read_list

def calc_media(arr):
    suma = 0
    for i in arr:
        suma += i

    resultado = suma / len(arr)
    return resultado

def find_nearest(arr,resultado_media):
    min_num = arr[0]
    nearest_num = 0
    for i in arr:
        resta = abs(resultado_media - i)
        if resta < min_num:
            min_num = resta
            nearest_num = i

    return nearest_num 

arr = read_list()
resultado_media = calc_media(arr)

print (f"La mitjana es: {resultado_media}")
print(f"L'element més proper a la mitjana és: {find_nearest(arr,resultado_media)}")

