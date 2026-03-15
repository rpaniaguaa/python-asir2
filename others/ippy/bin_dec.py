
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

bin = input("Introduce un número en binario: ")
while check_bin_str(bin) == 'error':
    if check_bin_str(bin) == 'error':
        print("El número en binario no es correcto")
        bin = input("Introduce un número en binario: ")

print("Resultado: ",bin_dec(bin))