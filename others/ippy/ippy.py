#Comando analizador ipv4
import sys
import argparse

#Functions

def dec_bin(num):
    binario = ""

    while num > 0:
        div = num % 2
        binario+= str(div)
        num =num // 2 #evita decimales

    return binario[::-1].zfill(8)

def is_ip_valid(ip_string):
    parts = ip_string.split('.')
    if len(parts) != 4:
        print("Invalid IP format: Must be in OCT1.OCT2.OCT3.OCT4 format")
        sys.exit(1)
    ip = []
    for part in parts:
        if not part.isdigit():
            print(f"Invalid octet: '{part}' is not a number")
            sys.exit(1)
        num = int(part)
        if not 0 <= num <= 255:
            print(f"Invalid octet: {num} not in range 0-255")
            sys.exit(1)
            
        ip.append(num)
    return ip

def is_mask_valid(mask_string):
    octetos = mask_string.split('.')
    bin_list = []
    mask = []

    if len(octetos) != 4:
        print("Invalid Mask format: Must be in OCT1.OCT2.OCT3.OCT4 format")
        sys.exit(1)
    
    
    for octeto in octetos:
        if not octeto.isdigit():
            print(f"Invalid octet: '{octeto}' is not a number")
            sys.exit(1)

        num = int(octeto)
        bin_list.append(dec_bin(num))
        mask.append(num)

    bin_mask = ''.join(bin_list)
    if '01' in bin_mask:
            print(f"Invalid netmask")
            sys.exit(1)
        
    
    return mask
    
        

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
  
def has_class(ip_class, mask): 
    default_masks = {
        'A': '255.0.0.0',
        'B': '255.255.0.0',
        'C': '255.255.255.0'
    }
    
    if ip_class in default_masks and mask != default_masks[ip_class]:
        print("Class: Without class")
    else:
        print(f"Class: {ip_class}")


def count_bit(bin_str,bit):
    count=0
    for b in range(len(bin_str)):
        if bin_str[b] == bit:
            count+=1
        else:
            break
    return count

#Comand help
parse = argparse.ArgumentParser(
    prog='ippy',
    description='Analyzes an IP addresss. Show its class, IP Network, binary IP'
    )
#Parameters
parse.add_argument('-i','--ip',type=str,required='True',help=" IP address")
parse.add_argument('-m','--mask',type=str,help='Netmask [OCT1.OCT2.OCT3.OCT4]')
parse.add_argument('-c','--cidr',action='store_true',help='Network prefix: /number')
parse.add_argument('-d','--default-mask',action='store_true',help="Use it if the IP hasn\'t been subneted or the IP has the default mask")
parse.add_argument('-b','--binary',action='store_true',help='Convert decimal IP to binary IP')

args = parse.parse_args() #keep all parameters typed by users

# parameters values
ip = is_ip_valid(args.ip)
ip_class = check_ip_class(ip[0])


#Parameter -d y -m

if args.default_mask and args.mask:
    print("Cannot use --default-mask with --mask")
    sys.exit(1)

elif args.default_mask and args.cidr: #Parameter -d y -c
    default_masks = {
        'A': '255.0.0.0',
        'B': '255.255.0.0',
        'C': '255.255.255.0'
    }

    match default_masks[ip_class]:
        case '255.0.0.0':
            print(f"IP: {ip[0]}.{ip[1]}.{ip[2]}.{ip[3]}/8")
        case '255.255.0.0':
            print(f"IP: {ip[0]}.{ip[1]}.{ip[2]}.{ip[3]}/16")
        case '255.255.255.0':
            print(f"IP: {ip[0]}.{ip[1]}.{ip[2]}.{ip[3]}/24")
        case _:
            print(f"IP: {ip[0]}.{ip[1]}.{ip[2]}.{ip[3]}")
            
    print(f"NetMask: {default_masks[ip_class]}")
    print(f"Class: {ip_class}")

elif args.default_mask: #Parameter -d
    default_masks = {
        'A': '255.0.0.0',
        'B': '255.255.0.0',
        'C': '255.255.255.0'
    }
    print(f"IP: {ip[0]}.{ip[1]}.{ip[2]}.{ip[3]}")
    print(f"NetMask: {default_masks[ip_class]}")
    print(f"Class: {ip_class}")

elif args.mask and args.cidr: #Parameter -m and -c
    mask = is_mask_valid(args.mask)
    n_bits_red=0

    for i in range(len(mask)):
        num = mask[i]
        n_bits_red +=count_bit(dec_bin(num),'1') 
    print(f"IP: {ip[0]}.{ip[1]}.{ip[2]}.{ip[3]}/{n_bits_red}")
    print(f"NetMask: {mask[0]}.{mask[1]}.{mask[2]}.{mask[3]}")
    c_mask = []
    for i in range(len(mask)):
        num = str(mask[i])
        c_mask.append(num)

    mask = '.'.join(c_mask)
    has_class(ip_class,mask)

elif args.mask: #Parameter -m
    mask = is_mask_valid(args.mask)
    print(f"IP: {ip[0]}.{ip[1]}.{ip[2]}.{ip[3]}")
    print(f"NetMask: {mask[0]}.{mask[1]}.{mask[2]}.{mask[3]}")
    c_mask = []
    for i in range(len(mask)):
        num = str(mask[i])
        c_mask.append(num)

    mask = '.'.join(c_mask)
    has_class(ip_class,mask)

if args.binary:
    ip = is_ip_valid(args.ip)
    if args.mask:
        mask = is_mask_valid(args.mask)
        print(f"Binary IP: {dec_bin(ip[0])}.{dec_bin(ip[1])}.{dec_bin(ip[2])}.{dec_bin(ip[3])}")
        print(f"Binary NetMask: {dec_bin(mask[0])}.{dec_bin(mask[1])}.{dec_bin(mask[2])}.{dec_bin(mask[3])}")
    elif args.default_mask:
        default_masks = {
            'A': [255, 0, 0, 0],
            'B': [255, 255, 0, 0],
            'C': [255, 255, 255, 0]
        }
        default = default_masks[ip_class]
        print(f"Binary IP: {dec_bin(ip[0])}.{dec_bin(ip[1])}.{dec_bin(ip[2])}.{dec_bin(ip[3])}")
        print(f"NetMask: {dec_bin(default[0])}.{dec_bin(default[1])}.{dec_bin(default[2])}.{dec_bin(default[3])}")

