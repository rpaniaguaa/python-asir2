def dec_bin(num):
    binario = ""

    while num > 0:
        div = num % 2
        binario+= str(div)
        num =num // 2 #evita decimales

    return binario[::-1]

num = int(input("Introduce un número: "))
print(f"{num} en binario es: ",dec_bin(num))