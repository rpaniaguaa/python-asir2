
def separate_text(text):
    letters = []
    for letter in text.lower():
        if letter.isalpha():
            letters.append(letter)
    return letters

def count_vocales(letters,vocales):
    get_key_vocales = list(vocales.keys())

    for letter in letters:
        if letter in get_key_vocales:
            vocales[letter] = vocales.get(letter,0)+1


def read_dicc(dicc):

    for key, value in  dicc.items():
        print(f"{key}: {value}")


if __name__ == '__main__':
    vocales = {
        'a':0,
        'e':0,
        'i':0,
        'o':0,
        'u':0
    }
    text = input()
    letters = separate_text(text)
    count_vocales(letters,vocales)
    read_dicc(vocales)
    