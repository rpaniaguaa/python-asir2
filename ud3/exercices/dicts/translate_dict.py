'''
Crea un programa que traduïsca paraules de l'anglès al valencià.

El programa ha de:

    1.Crear un diccionari amb almenys 10 paraules en anglès i la seua traducció.
    2.Llegir una frase en anglès.
    3.Traduir cada paraula al valencià si existeix en el diccionari.
        3.1.Si no existeix, deixar-la igual.
    4.Mostrar la traducció completa.
'''

from word_counter import keep_str_in_arr

def translation_arr(translations,words):
    for i in range(len(words)):
        if words[i] in translations:
            words[i] = translations[words[i]]
    
    return words

def list_to_str(text_translated):
    frase_vlc =" ".join(text_translated)
    return frase_vlc

translations = {
    "hello": "hola",
    "world": "món",
    "cat": "gato",
    "dog": "gos",
    "food": "menjar",
    "water": "aigua",
    "house": "casa",
    "car": "cotxe",
    "book": "llibre",
    "computer": "ordinador",
    "this" : "açò"
}

text = input("Introduex una frase en anglès: ")
words = keep_str_in_arr(text)
text_translated = translation_arr(translations,words)
print(list_to_str(words))