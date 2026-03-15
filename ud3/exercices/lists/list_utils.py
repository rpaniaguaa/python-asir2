'''
Crea un mòdul anomenat list_utils que continga les següents funcions:

    -read_list(): Llegeix una llista d'enters des de l'entrada estàndard. Primer demana a l'usuari el 
    nombre d'elements de la llista, i després demana cada element un per un. Retorna la llista d'enters.

    -min(lst): Rep una llista d'enters i retorna el valor mínim.
    -max(lst): Rep una llista d'enters i retorna el valor màxim.
    -sum(lst): Rep una llista d'enters i retorna la suma de tots els elements.
    -reverse(lst): Rep una llista i retorna una nova llista amb els elements en ordre invers.
    -find(lst, value): Rep una llista i un valor, i retorna la posició de la primera ocurrència del valor en la llista. Si el valor no es troba, retorna -1    

    -equals(lst1, lst2): Rep dues llistes i retorna True si són iguals o False en cas contrari.
    Dos llistes són iguals si tenen el mateix nombre d'elements i els elements en les mateixes posicions són iguals.



'''

def read_list():
    array = []
    n_elements = int(input("Introduix el nombre de elements: "))
    for i in range(n_elements):
        num = int(input(f"[{i}]: "))
        array.append(num)
    return array


def min(my_list):
    lower_num = my_list[0]

    for i in range(len(my_list)):
        if my_list[i] < lower_num:
            lower_num = my_list[i]
    
    return lower_num


def max(my_list):
    upper_num = my_list[0]

    for i in range(len(my_list)):
        if my_list[i] > upper_num:
            upper_num = my_list[i]
    
    return upper_num


def sum(my_list):
    result = 0
    for i in range(len(my_list)):
        result += my_list[i]
    
    return result


def equals(lst1,lst2):
    if len(lst1) != len(lst2):
        return False

    for i in range(len(lst1)):
        if lst1[i] != lst2[i]:
            return False
    
    return True


def reverse(my_list):
    return my_list[::-1] 


def find(lst,value):
    
    for i in lst:
        if value != i:
            found = False
        else:
            found = True
            break
    return found

if __name__ == '__main__':
    my_list = read_list()
    lst1 = [1,2,3]
    lst2 = [1,2,4]
    print(min(my_list))
    print(max(my_list))
    print(sum(my_list))
    print(equals(lst1,lst2))
    print(reverse(my_list))
    print(find(my_list,3))