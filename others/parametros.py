import sys

# Comprobación de seguridad, ejecutar sólo si se reciben 2 argumentos reales

try:
    if len(sys.argv) > 2 and len(sys.argv) <= 3:
            print("IP: ",sys.argv[1])
            print("MASK: ",sys.argv[2])

    ip = sys.argv[1]

    arr = ip.split(".")

    for i in range(len(arr)):
        print(arr[i])
except IndexError:
        print("Error: [IP] [NETMASK]")

