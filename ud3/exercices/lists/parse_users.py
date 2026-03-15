'''
Crea un programa que reba línies del fitxer /etc/passwd fins que trobe la paraula END.

El programa mostrarà tots els usuaris que tinguen configurada la shell /bin/bash 
i mostrarà la seua carpeta d'usuari.
'''

def is_shell_bash(linea):
    return linea[6] == "/bin/bash"

def recorrer_array(arr):
    for i in arr:
        print(i)

users_bash = []
user = input()

while user != "END":
    linea = user.split(":")

    if user == "END":
        break
    elif is_shell_bash(linea):
        string = f"{linea[0]} ({linea[5]})"
        users_bash.append(string)
    
    user = input()


recorrer_array(users_bash)


   

