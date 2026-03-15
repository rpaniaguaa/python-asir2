from list_utils import read_list

def elements_swaped(arr,elem1,elem2):
    if len(arr) <= 1:
        print("Error: el array es muy pequeño")
    else:
        aux = 0
        aux = arr[elem1]
        arr[elem1] = arr[elem2]
        arr[elem2] = aux
        print(arr)

arr = read_list()
elem1 = int(input("Introduce el primer elemento a intercambiar: "))
elem2 = int(input("Introduce el segundo elemento a intercambiar: "))
elements_swaped(arr,elem1,elem2)
