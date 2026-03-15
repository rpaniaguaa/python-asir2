'''
Crea un programa que analitze la freqüència de cada lletra en un text.

El programa ha de llegir un text de l'usuari i mostrar la freqüència de cada lletra 
(sense distingir majúscules de minúscules), ordenades de major a menor freqüència.
'''


def count_letters(text):
    dicc = {}
    for letter in text.lower():
        if letter.isalpha():
            dicc[letter] = dicc.get(letter,0)+1

    return dicc


def read_dicc(dicc):
    for key, value in sorted(dicc.items(),key=lambda t: t[1], reverse=True):
        print(f"{key}: {value}")


if __name__ == '__main__':
    text = input("Introdueix un text: ")
    dicc = count_letters(text)
    read_dicc(dicc)