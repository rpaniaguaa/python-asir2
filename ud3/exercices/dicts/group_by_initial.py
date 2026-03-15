'''
Crea un programa que agrupe paraules per la seua inicial.

El programa ha de llegir una llista de paraules i crear un diccionari on les claus són les lletres 
inicials i els valors són llistes de paraules que comencen amb eixa lletra.

El programa ha de continuar llegint paraules fins que l'usuari introduïsca una línia buida.
'''

def get_first_letter(words):
    dicc = {}
    for word in words:
        letra = word[0]

        if letra not in dicc:
            dicc[letra] = []
        
        dicc[letra].append(word)
    return dicc
            

def read_dicc(dicc):
    for letter,words in dicc.items():
        print(f"{letter}: {words}")
        

if __name__ == '__main__':
    words = []
    word = input("Paraula: ")

    while word: #si word es null or '' => False
        words.append(word)
        word = input("Paraula: ")

    first_letter = get_first_letter(words)
    read_dicc(first_letter)
