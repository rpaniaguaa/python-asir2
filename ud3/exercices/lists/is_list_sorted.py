'''
Crea un programa que determine si una llista d'enters està ordenada ascendentment o no.
'''
from list_utils import read_list

def is_list_ordered_asc(arr):
    bigger = 0
    for i in range(len(arr)):
        if arr[i] > bigger:
            bigger = arr[i]
            ordered = True
        else:
            ordered = False
            break
    return ordered

arr = read_list()

if is_list_ordered_asc(arr):
    print("La llista està ordenada ascendentment.")
else:
    print("La llista no està ordenada ascendentment.")