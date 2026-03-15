'''
Crea un programa que demane a l'usuari un nombre enter entre 1 i 12 i 
mostre el nom del mes corresponent. Si l'usuari introdueix un nombre fora d'aquest rang,
el programa ha de mostrar un missatge d'error i tonarà a demanar el nombre fins que l'usuari 
introduesca un valor vàlid.
'''
'''
def get_month(num):
    match num:
        case 1:
            return "Gener"
        case 2:
            return "Febrer"
        case 3:
            return "Març"
        case 4:
            return "Abril"
        case 5:
            return "Maig"
        case 6:
            return "Juny"
        case 7:
            return "Juliol"
        case 8:
            return "Agost"
        case 9:
            return "Setembre"
        case 10:
            return "Octubre"
        case 11:
            return "Novembre"
        case 12:
            return "Decembre"
'''

def get_month(num):
    months = ["Gener","Febrer","Març","Abril","Maig","Juny","Juliol","Agost","Setembre","Octubre","Novembre","Desembre"]
    return months[num-1]

def is_valid_month(num):
    return num >= 1 and num <= 12

num = int(input())

while not is_valid_month(num):
    print(f"El valor '{num}' no és vàlid.")
    num = int(input())

print(get_month(num))