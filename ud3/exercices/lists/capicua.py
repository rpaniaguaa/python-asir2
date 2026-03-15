'''
Crea un programa que indique si una llista d'enters és cap i cua, és a dir, 
que si llegim la llista des del principi o des del final, 
donarà el mateix resultat.
'''
from list_utils import read_list

def is_equal_start_and_end(capicua_arr):
    
    if len(capicua_arr) == 1:
        return True
    
    half_arr = len(capicua_arr) // 2

    cap = capicua_arr[0:half_arr]
    old_cua = capicua_arr[-half_arr:]
    new_cua = old_cua[::-1]
    
    for i in range(len(cap)):
        if cap[i] == new_cua[i]:
            result = True
        else:
            result = False
            break

    return result

capicua_arr = read_list()

if is_equal_start_and_end(capicua_arr):
    print("La llista es cap y cua")
else:
    print("La llista no és cap i cua.")
    