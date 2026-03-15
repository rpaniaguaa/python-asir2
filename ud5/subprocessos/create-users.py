import os
import sys
import subprocess
import argparse

def capture_colums(user):
    dicc = {}
    dicc["name"]=user[0]
    dicc["surname"]=user[1]
    dicc["password"]=user[2]
    return dicc

def make_user_name(dicc):
    name = dicc["name"]
    surname = dicc["surname"]
    username = f"{name[0]}{surname}"
    return username.lower()

def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("filecsv",type=str)
    parse.add_argument("-d","--dry",action="store_true")
    return parse

def exist_user(username):
    #Evitamos mostrar errores o salida estándar del comando id y lo mandamos a /dev/null.
    exist_user = subprocess.run(['id',username],stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return exist_user.returncode == 0

def create_user(username,dry=False):

    if dry:
        if exist_user(username):
            print(f"[DRY]: El usuario: {username} ya existe.")
        else:
            print(f"[DRY]: User {username} creado")

    elif exist_user(username):
        print(f"El usuario: {username} ya existe.")
        
    else:
        subprocess.run(['useradd','-m','-d',f'/home/{username}','-s','/bin/bash',username],check=True)
        print(f"Usuario {username} añadido")


def create_password(username,password):
    
    #Se recomienda asignar un salto de línea para procesar la entrada correctamente con chpasswd
    text_input=f"{username}:{password}\n"
    subprocess.run(['chpasswd'],input=text_input,text=True,check=True)
    print(f"Contraseña del usuario {username} añadida")


def read_csv(file):
    users_arr = []
    with open(file,'r') as f:
        for line in f:
            users_arr.append(line.strip().split(","))
    return users_arr

if __name__ == '__main__':
    parse = get_parse()
    args = parse.parse_args()
    file = args.filecsv
    users = read_csv(file)

    if os.geteuid() != 0:
        print("Error: No se puede ejecutar el fichero: Permiso denegado")
        sys.exit(1)

    elif args.dry:
        for user in users:
            dicc_user = capture_colums(user)
            username = make_user_name(dicc_user)
            password = dicc_user["password"]

            create_user(username,args.dry)
            print()

    else:

        for user in users:
            dicc_user = capture_colums(user)
            username = make_user_name(dicc_user)
            password = dicc_user["password"]

            create_user(username)
            create_password(username,password)
            print()







