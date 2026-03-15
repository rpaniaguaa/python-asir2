'''
Crea un programa per a gestionar un torneig de Go.

    Cada participant introdueix el seu nom (una línia) i la puntuació (una altra línia).
    El procés acaba quan s'introduïsca la paraula clau END.
    El programa ha de mostrar el guanyador i la seua puntuació.
'''
participante = input("Participante: ")

key_word = "END"
max_puntuacion=0
participante_ganador = "" #Almacena al principante actual si este tiene la puntuación más alta
participante_actual = "" #Almacena al participante para determinar si tiene la puntuación más alta

while participante != key_word:
    participante_actual = participante

    if participante != key_word:
        puntuacion = int(input("Puntuación: "))
        participante = input("Participante: ")

        if  puntuacion > max_puntuacion:
            max_puntuacion = puntuacion
            participante_ganador = participante_actual

    else:
        break




print(f"Puntuacion más alta: {participante_ganador} -> {max_puntuacion}")