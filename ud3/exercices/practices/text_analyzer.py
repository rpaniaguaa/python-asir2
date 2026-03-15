'''
Crea un programa que analitze un text introduït per l'usuari.

El programa ha de llegir un text i mostrar les següents estadístiques:

    Nombre total de paraules.
    Nombre total de caràcters (sense comptar espais).
    Paraula més llarga.
    Paraula més curta.
    Nombre de paraules úniques.
    Nombre d'aparicions de cada paraula.

'''

def separate_words(text):
    words_separated_by_space = text.split(" ")
    return words_separated_by_space

def separate_letters(text):
    letters_separated = []
    for letter in text:
        if letter != ' ' and letter != "'":
            letters_separated.append(letter)
    return letters_separated
        

def count_strings_or_words(string):
    count = 0
    for i in string:
        count+=1
    return count


def get_longest_word(words_separated):
    max = 0
    for word in words_separated:
       word_characters = count_strings_or_words(word)
       if word_characters > max:
        max = word_characters
        longest_word = word
    return longest_word


def get_shortest_word(words_separated):
    min = len(words_separated)
    for word in words_separated:
        word_characters = count_strings_or_words(word)
        if word_characters < min and word_characters != 1:
            min = word_characters
            shortest_word = word
    return shortest_word


def count_uniq_words(words_separated):
    uniq_words = []
    for word in words_separated:
        if words_separated.count(word) == 1:
            uniq_words.append(word)
    return count_strings_or_words(uniq_words)


def show_words_and_times(words_separated):
    dicc = {}
    for word in words_separated:
        if word not in dicc:
            dicc[word]=1
        else:
            dicc[word]+=1
    return dicc


def read_dicc(show_words):
    for key,value in show_words.items():
        print(f"- {key}: {value}")

if __name__ == '__main__':
    
    text = input()
    words_separated = separate_words(text)
    letters_separated = separate_letters(text)
    show_words = show_words_and_times(words_separated)

    print(f"Nombre de paraules: {count_strings_or_words(words_separated)}")
    print(f"Nombre de lletres: {count_strings_or_words(letters_separated)}")
    print(f"Paraula més llarga: {get_longest_word(words_separated)}")
    print(f"Paraula més curta: {get_shortest_word(words_separated)}")
    print(f"Nombre de paraules úniques: {count_uniq_words(words_separated)}")
    print("Aparicions de cada paraula: ")
    read_dicc(show_words)
