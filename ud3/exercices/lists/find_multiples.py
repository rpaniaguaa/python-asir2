'''
Crea un programa que trobe tots els múltiples d'un nombre donat en una llista d'enters.
'''
from list_utils import read_list

def get_mults(arr_mult,num):
    multiplos_num = []
    for i in range(len(arr_mult)):
        if (arr_mult[i] % num) == 0:
            multiplos_num.append(arr_mult[i])

    return multiplos_num

arr_mult = read_list()
num = int(input("Introdueix un nombre per trobar els seus múltiples: "))
print(f"Els múltiples de {num} en la llista són: {get_mults(arr_mult,num)}")
