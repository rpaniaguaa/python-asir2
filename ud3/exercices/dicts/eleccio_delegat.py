'''
Crea un programa que indique quin alumne ha estat elegit delegat de classe segons els vots dels companys.

El programa ha de:

    Demanar els vots dels alumnes fins que s'escriga una línia buida.
    Comptar els vots i determinar quin alumne ha rebut més vots.

'''
def count_votos(candidatos):
    votos = {}
    for candidato in candidatos:
        votos[candidato] = votos.get(candidato,0)+1

    return votos
    
def get_max_voto(votos): 
    max_voto = 0
    for candidato, n_votos in votos.items():
        if n_votos > max_voto:
            max_voto = n_votos

    return max_voto    

def selected_students(votos,max_voto):
    for candidato, n_votos in votos.items():
        if n_votos == max_voto:
            return candidato

def is_tie(votos,max_voto):
   votos_candidatos = list(votos.values())
   return  votos_candidatos.count(max_voto) != 1

def read_dicc(votos):
    for candidato,n_votos in votos.items():
        print(f"{candidato}: {n_votos}")

if __name__ == '__main__':
    print("--ELECCIÓN DELEGADO---")

    candidatos = []
    nombre = input("_> ")

    while nombre:
        candidatos.append(nombre)
        nombre = input("_> ")

    votos = count_votos(candidatos)
    max_voto = get_max_voto(votos)
    ganador = selected_students(votos,max_voto)

    if is_tie(votos,max_voto):
        read_dicc(votos)
        print("Ha habido empate")
    else:
        read_dicc(votos)
        print(f"El delegado es: {ganador} con {max_voto} votos")

