'''
Crea un programa que demane a l'usuari un nombre enter de minuts i mostre de 
quantes hores completes i quants minuts addicionals es compon aquest temps.
'''

minutos = int(input("Introduce los minutos deseados: "))
horas = minutos/60
horas_sin_decimales = round(horas)
decimales_horas = round(horas,2)-horas_sin_decimales
print(f"{horas_sin_decimales} h y {round(decimales_horas*60)} min")