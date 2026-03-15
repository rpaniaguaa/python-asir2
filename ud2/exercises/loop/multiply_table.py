'''
Crea un programa que demane a l'usuari un enter i 
mostre per pantalla la seua taula de multiplicar del 1 al 9.
'''
def print_table_mult(num):
    for i in range(1,11):
        print(f"{num} * {i:2d} = {i*num}")

if __name__ == '__main__':#Evitamos ejecutar esta parte del código al importar la función
    num = int(input("Introduce un número: "))
    print_table_mult(num)