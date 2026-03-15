'''
Donat un número d'entreada, escriu un programa que mostre un mosaic d'aquesta mida on:

    La diagonal principal es representa amb una X.
    La part inferior es representa amb una D.
    La part inferior es representa amb una U.

'''

num = int(input("Introduce un número: "))

for i in range(num):
    for j in range(num):
        if j == i:
            print("X",end="")
        if j+1 > i:
            print("U",end="")
        else:
            print("D",end="")
    print()
