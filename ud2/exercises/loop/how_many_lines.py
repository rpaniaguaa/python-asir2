'''
Crea un programa que vaja llegint línies de text introduïdes per l'usuari. 
El procés acaba quan s'introduïsca una línia que continga la paraula clau END. 
El programa ha de mostrar el nombre de línies introduïdes (sense comptar la línia END).
'''
print("===BLOG NOTAS===\n")
text = input()

def count_until_end(text):
    key_word="END"
    i=1
    while text != key_word:
        text = input()
        i+=1
    return i-1

print("Lineas: ",count_until_end(text))
