"""
Crea una programa que demane a l'usuari un nombre de persones i un nombre de galetes.
Si a tots els corresponen el mateix nombre de galetes, mostra Let's eat!. 
En canvi, si no es poden repartir equitativament, mostra Let's fight!
"""

def equal_num_cookies_for_everybody(n_cookies,n_personas):
    return n_cookies % n_personas == 0

n_personas = int(input("Introduce el número de personas: "))
n_cookies = int(input("Introduce el número de galletas: "))

if equal_num_cookies_for_everybody(n_cookies,n_personas):
    print("Let's eat")
else:
    print("Let's fight")
