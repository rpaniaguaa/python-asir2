'''
Crea un programa que compte el nombre d'ocurrències de cada paraula en un text.

El programa ha de llegir un text de l'usuari (una sola línia) i mostrar quantes vegades 
apareix cada paraula, ordenades alfabèticament.
'''

def keep_str_in_arr(text):
    each_word_sentence = text.split(' ')
    return each_word_sentence

def append_words_to_dicc(words):
    dicc = {}
    for word in words:
        if word not in dicc:
            dicc[word]=1
        else: 
            dicc[word]+=1  
    
    return dicc

def read_dicc(dicc):
    for key, value in dicc.items():
        print(f"{key}: {value}")

if __name__ == '__main__':
    text = input("Introdueix un text: ")
    words = keep_str_in_arr(text)
    times_word_appears = append_words_to_dicc(words)
    read_dicc(times_word_appears)