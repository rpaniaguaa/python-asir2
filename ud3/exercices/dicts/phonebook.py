'''
Crea un programa que gestione una agenda telefònica simple.

El programa ha de permetre a l'usuari:

    Afegir un contacte (nom i telèfon).
    Buscar un contacte per nom.
    Eliminar un contacte.
    Mostrar tots els contactes.
    Eixir.

'''

def menu():
    print("=== AGENDA TELEFÒNICA ===")
    print("1. Afegir contacte")
    print("2. Buscar contacte")
    print("3. Eliminar contacte")
    print("4. Mostrar tots els contactes")
    print("5. Eixir")

def add_contact(nombre,tlf,agenda_tlf,id_contacto):
    
    if id_contacto not in agenda_tlf:
        agenda_tlf[id_contacto] = {}
        agenda_tlf[id_contacto]["Nom"] = nombre
        agenda_tlf[id_contacto]["Telèfon"] = tlf
    
    return agenda_tlf

def read_agenda(agenda_tlf):
    # el "_" en python sirve para ignorar valores, en este caso, ignoramos id_contacto
    for _ ,contactos in agenda_tlf.items():
        print()
        for nom,tlf in contactos.items():
            print(f"{nom}: {tlf}")
    
    print()

def search_contact(name,agenda_tlf):
    tlf_found = 0
    for id, contactos in agenda_tlf.items():
        for key, value, in contactos.items():
            if value == name:
                tlf_found  = agenda_tlf[id]["Telèfon"]
                break
    
    return tlf_found

def delete_contact(name,agenda_tlf):
    find_id =0
    for id, contactos in agenda_tlf.items():
        for key, value, in contactos.items():
            if value == name:
                find_id = id
                break
    if find_id != 0:
        del agenda_tlf[find_id]
        return find_id
    else:
        return 0



agenda_tlf = {}
id_contacto=1
menu()
option = int(input("Opció: "))

while True :
    
    match(option):
        case 1:

            name = input("Nom: ")
            tlf = int(input("Telèfon: "))
            add_contact(name,tlf,agenda_tlf,id_contacto)
            print("Contacte afegit")
            id_contacto+=1

        case 2:

            name = input("Nom: ")
            if search_contact(name,agenda_tlf) == 0:
                print(f"No s'ha trobat el número de {name}")
            else:
                print(f"Telèfon de {name}: {search_contact(name,agenda_tlf)}")

        case 3:

            name = input("Nom: ")
            if delete_contact(name,agenda_tlf) != 0:
                print("Contacte eliminat")
            else:
                print("Error: el contact no existeix")

        case 4:

            read_agenda(agenda_tlf)
            
        case 5:

            print("Adeu!")
            break

        case _:

            print("Error: Opció no vàlida")

    print()
    menu()
    option = int(input("Opció: "))

