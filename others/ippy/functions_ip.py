def check_bin_str(bin):
    for i in bin:
        if i == '0' or i == '1':
            continue
        else:
            return 'error'
            break

def potencia(base,exponente):
    resultado = 1
    for i in range(exponente):
        resultado*=base
    
    return resultado

def bin_dec(bin):
    suma=0
    for i in range(len(bin)):
        bit = int(bin[-(i+1)])  
        suma += bit * potencia(2, i)

    return suma

def dec_bin(num):
    binario = ""

    while num > 0:
        div = num % 2
        binario+= str(div)
        num =num // 2 #evita decimales

    return binario[::-1].zfill(8)
