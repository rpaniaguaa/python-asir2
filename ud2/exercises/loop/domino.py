#Escriu un programa que mostre totes les fitxes del dominó existents, en el format indicat.
for i in range(7):
    for j in range(i,7):
        print(f"{i}|{j} ",end="")
    print()