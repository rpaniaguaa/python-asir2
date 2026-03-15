'''
Crea un programa que demane a l'usuari un nombre enter i 
mostre totes les potències de 2 fins a la potència indicada (inclosa).
'''

def power_until_num(num,base=2):
    
    for i in range(num+1):
        resultado = base ** i
        print(f"2 ^ {i} = {resultado}")

num = int(input())
power_until_num(num)