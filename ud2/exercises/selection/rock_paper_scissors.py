
def rps(jugador1,jugador2):
    if jugador1 == jugador2:
        return "Empate"
    elif (jugador1 == "piedra" and jugador2 == "tijera") or (jugador1 == "tijera" and jugador2 == "papel") or (jugador1 == "papel" and jugador2 == "piedra"):
        return "Jugador 1 gana"
    elif (jugador2 == "piedra" and jugador1 == "tijera") or (jugador2 == "tijera" and jugador1 == "papel") or (jugador2 == "papel" and jugador1 == "piedra"):
        return "Jugador 2 gana"
    else:
        return "Error: opcion no válida [piedra, papel o tijera]"

print("-piedra")
print("-papel")
print("-tijera")

jugador1 = input("[jugador1] Introduce uno de los tres objetos: ")
jugador2 = input("[jugador2] Introduce un uno de los tres objetos: ")

print(rps(jugador1,jugador2))