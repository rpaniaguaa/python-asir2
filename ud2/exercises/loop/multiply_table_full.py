'''
Crea un programa que demane a l'usuari dos nombres i 
mostre les taules de multiplicar de tots els nombres entre els dos nombres introduits.
'''
from multiply_table import print_table_mult

num1 = int(input("Introduce un numero: "))
num2 = int(input("Introduce otro numero: "))

for i in range(num1,num2+1):
    print(f"=== TAULA DEL {i} ===")
    print_table_mult(i)