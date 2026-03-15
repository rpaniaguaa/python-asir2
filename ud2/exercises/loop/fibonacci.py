'''
Escriu un programa que, donat un nombre d'entreada, 
mostre els primer NN nombres de la successió de Fibonacci.
Aquesta successió es basa en que cada terme és la suma dels dos termes anteriors
'''

num = int(input("Introduce un número: "))
n0 = 0
n1 = 1

for i in range(num):
    print(n0)    
    n0,n1 = n1,n0+n1
    
