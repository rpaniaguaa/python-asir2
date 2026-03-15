from list_utils import read_list

def get_odds(arr):
    contador=0
    for i in range(len(arr)):
        if (arr[i] % 2) != 0:
            contador +=1
    return contador

arr = read_list()
print(f"Nombre de números imparells: {get_odds(arr)}")

