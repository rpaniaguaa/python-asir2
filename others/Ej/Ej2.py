bin1="11000"
bin2="1110000"
checksum = []
bin_checksum = ''

def bin_dec(bin):
    suma=0
    for i in range(len(bin)):
        bit = int(bin[-(i+1)])  
        suma += bit * pow(2, i)

    return suma

def check_bin_str(bin):
    
    for i in bin:
        if i == '0' or i == '1':
            estado = True
        else:
            estado = False
            break

    return estado

if len(bin1) > 8 or len(bin2) > 8:
     print("Error: las cadenas binarias solo pueden tener un máximo 8 bits")
     exit()
elif len(bin1) != 8:
       bin1 = bin1.zfill(8)    
elif len(bin2) != 8:
       bin2 = bin2.zfill(8)

for i in range(8):

    if not check_bin_str(bin1[i]) or not check_bin_str(bin2[i]):
        print("Error 1 or 0 only allowed")
        exit()
    else:
        if bin1[i] == '1' and bin2[i] == '1':
            checksum.append('1')
        else:      
            checksum.append('0')


for k in range(len(checksum)):
    bin_checksum +=checksum[k]

print(f"{bin_checksum} -> {bin_dec(bin_checksum)}")

