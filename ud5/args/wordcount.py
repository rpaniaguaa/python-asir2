import argparse
import sys
def create_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("-w","--words",action="store_true")
    parse.add_argument("-v","--verbose",action="store_true")
    parse.add_argument("-c","--characters",action="store_true")
    parse.add_argument("-l","--new-lines",action="store_true")

    return parse

def count_words(string):
    count=0
    for word in string.split():
        if word != '\n' or word != ' ':
            count+=1
    
    return count

def count_char(string):
    count=0
    for char in string:
        count+=1
    
    return count

def count_lines(string):
    count=1
    for l in string:
        if l == '\n':
            count+=1

    return count


if __name__ == '__main__':
    parse = create_parse()
    args = parse.parse_args()
    #string = input().strip()
    #permite leer hasta el final del echo y eliminaar espacios al principio y al final
    #La diferencia con el input, esque solo lee una línea.

    string_input = sys.stdin.read().strip()
    #print(string_input)

    #!!IMPORTANTE: Si Windows no muestra carácteres acentuados, utilizar el parámetro -X utf8
    #Antes de ejecutar el programa python

    if not args.words and not args.characters and not args.new_lines:
        
        if args.verbose:
            print("Paraules:",count_words(string_input))
        else:
            print(count_words(string_input))

    elif args.verbose:
        
        if args.words:
            print("Paraules:",count_words(string_input))
        
        if args.characters:
            print("Caràcters:",count_char(string_input))
        
        if args.new_lines:
            print("Linies:", count_lines(string_input))

    elif not args.verbose:
        if args.words:
            print(count_words(string_input))
        
        if args.characters:
            print(count_char(string_input))
        
        if args.new_lines:
            print(count_lines(string_input))
