'''
Crea un programa que valide un codi ISBN és correcte.

Els codi ISBN estan formats pels següents grups:

   1. Prefix (3 dígits): 978 o 979
   2. Grup d'identificació (1-5 dígits): Identifica el país o regió lingüística.
   3. Editor (1-7 dígits): Identifica l'editorial.
   4. Número de sèrie (1-6 dígits): Identifica l'obra específica.
   5. Dígit de control (1 dígit): S'utilitza per a la validació del codi.
        5.1 Aquest dígit es calcula mitjançant el mòdul 11 dels altres dígits.
        5.2 Si el resultat és 10, el dígit de control és 'X'.

'''

'''
Pasos para identificar un ISBN-13 válido
    0. Verificar los tres primeros dígitos si son 978 o 979
    1. Obtener los 12 primeros digitos
    2. Multiplicar los digitos de posiciones impares por 1 y pares por 3
    3. Sumar el resultado de las multiplicaciones
    4. Dividir el resultado entre 10, si el resto es 0, es válido.
       También se puede restar el resto entre 10, si el resultado es igual al último dígito, el ISBN es correcto
'''

def is_valid_prefix(prefix):
    return prefix == 978 or prefix == 979

def separate_digits(isbn):#Separamos los dígitos y los convertimos en enteros para poder realizar el cálculo.
    isbn_separated = []
    #Creamos una variable global para realizar una validación en la función is_valid_isbn()
    global last_digit 

    for i in isbn:
        int_digit = int(i)
        isbn_separated.append(int_digit)

    last_digit = isbn_separated.pop()

    return isbn_separated   


def is_par_position(digit_position):
    return digit_position % 2 == 0


def mult_digits(isbn_digits_separated):
    multiplicacion_digits = []
    #La funcion enumerate permite ver la posicion y elemento de un array.
    for digit_position, digit in enumerate(isbn_digits_separated, start=1):

        if is_par_position(digit_position):#Comprobamos que la posición es par
            multiplicacion_digits.append(digit*3)#Multiplicamos el elemento de la posición
        else:
            multiplicacion_digits.append(digit*1)
    return multiplicacion_digits


def sum_digits(isbn_digits_multiplied):
    suma = 0
    for i in isbn_digits_multiplied:
        suma += i
    return suma


def is_valid_isbn(digits_added):
    return (digits_added + last_digit) % 10 == 0


def get_prefix(isbn):
    return int(isbn[:3])


isbn=input("Introdueix un codi ISBN-13: ")

if len(isbn) != 13:
    print("Error: solo se permiten un ISBN de 13 dígitos ")
else:
    prefix = get_prefix(isbn) # Obtenemos el prefijo del ISBN
    isbn_digits_separated = separate_digits(isbn) #Cogemos los 12 digitos del ISBN
    isbn_digits_multiplied = mult_digits(isbn_digits_separated) #Multiplicamos los 12 digitos
    digits_added = sum_digits(isbn_digits_multiplied) #Sumamos los 12 digitos

    if is_valid_isbn(digits_added) and is_valid_prefix(prefix):
        print("El codi ISBN és vàlid.")
    else:
        print("El codi ISBN no és vàlid.")



