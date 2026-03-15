"""
Crea un programa que reba el número del mes (0-12) i retorne el nombre de dies que té.
"""

def month_days(mes):
    if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
        return 31
    elif mes == 2:
        return 28
    elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
        return 30
    else:
        return "Error: rango válido [1-12]"


mes = int(input("Introduce un número: "))
print(month_days(mes))