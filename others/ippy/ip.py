#Analizador IPv4

from functions_ip import dec_bin

def check_ip_range(octeto): #Devuelve falso si el octeto no está dentro del rango 0-255
    if octeto >= 0 and octeto <= 255:
        return True
    else:
        return False

def check_ip_class(octeto1):
    if octeto1 >= 0 and octeto1 <= 127:
        return 'A'
    elif octeto1 >= 128 and octeto1 <= 191:
        return 'B'
    elif octeto1 >= 192 and octeto1 <= 223:
        return 'C'
    elif octeto1 >= 224 and octeto1 <= 239:
        return 'D'
    elif octeto1 >= 240 and octeto1 <= 255:
        return 'E'

def default_ip_mask(octeto1):
    match check_ip_class(octeto1):
        case 'A': 
            return 'Prefijo de red: /8 | Máscara: 255.0.0.0'
        case 'B':
            return 'Prefijo de red: /16 | Máscara: 255.255.0.0'
        case 'C':
            return 'Prefijo de red: /24 | Máscara: 255.255.255.0'
    
octetos = []
for i in range(4):
    while True:
        try:
            octeto = int(input(f"Introduce el octeto {i+1}: "))

            if not check_ip_range(octeto):
                print("Error: rango permitido [0-255]")            
            else:
                octetos.append(octeto)
                break

        except ValueError:
            print("Error: solo se permiten números enteros")



print(f"IP: {octetos[0]}.{octetos[1]}.{octetos[2]}.{octetos[3]}")
print(f"Clase:{check_ip_class(octetos[0])} ")
print(default_ip_mask(octetos[0]))
print(f"IP binaria: {dec_bin(octetos[0])}.{dec_bin(octetos[1])}.{dec_bin(octetos[2])}.{dec_bin(octetos[3])}")