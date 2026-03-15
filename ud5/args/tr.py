import argparse
import sys

def create_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("char",type=str)
    parse.add_argument("subchar",type=str)

    return parse

def replace(string,char,subchar):
    replaced_str=""
    for caracter in string:
        if caracter == char:
            replaced_str+=subchar
        else:
            replaced_str += caracter
    
    return replaced_str


if __name__ == '__main__':
    parse = create_parse()
    args = parse.parse_args()
    '''
    Para almacenar la salida de una tubería, usaremos la función input y la función
    strip() para eliminar los espacios en blanco al principio y al final.

     La función input(), es capaz de interpretar la salida de echo como entrada para el programa.
     Eso es debido a que si hay datos esperando en ese flujo, 
     los toma inmediatamente sin esperar a que escribas nada en el teclado.
    '''
    string = input().strip()
    replaced_string = replace(string,args.char,args.subchar)
    print(replaced_string)
    
    
