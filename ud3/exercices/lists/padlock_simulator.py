'''
Crea un programa que simule un cadenat de seguretat en el com el que es mostra a la imatge, on 
l'usuari pot prémer els números per intentar obrir el cadenat.

Cada número pot estar premut o no i el cadenat s'obre quan es prem la combinació correcta.

El programa ha de permetre a l'usuari prémer els números del 0 al 8 i 
mostrarà l'estat actual del cadenat després de cada número premut.

El programa acabarà quan l'usuari introduïsca el número 0.
'''

def print_padlock(padlock_btns):
    half = len(padlock_btns)//2

    for i in range(half):
        print(f"{i+1}: [{"X" if padlock_btns[i] else " "}]",end=" ")
        j = i + half
        print(f"{j+1}: [{"X" if padlock_btns[j] else " "}]")

def btn_pressed(num,padlock_btns):
    if padlock_btns[num-1] == False:
        padlock_btns[num-1] = True
    else:
        padlock_btns[num-1] = False


def is_valid_num(num):
    return num >=0 and num <=8

padlock_btns = [False]*8

print_padlock(padlock_btns)
num = int(input("> "))

while num != 0:

    if is_valid_num(num):
        btn_pressed(num,padlock_btns)
        print_padlock(padlock_btns)
        num = int(input("> "))
    else:
        print(f"Error: {num} no es válido")
        num = int(input("> "))






