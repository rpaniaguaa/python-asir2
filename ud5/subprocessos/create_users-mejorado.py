import argparse
import os
import csv
import subprocess

def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("file")
    parse.add_argument("--dry",action="store_true")
    return parse

def exist_user(username):
    uid= subprocess.run(['id','-u',username],text=True,stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return uid.returncode

def get_username(name,surname):
    username = name[0]+surname
    return username.lower()


def read_csv(file):
    with open (file, 'r') as file:        
        reader = csv.DictReader(file)
        for row in reader:
            username = get_username(row['nom'],row['cognoms'])
            password = row['data_naixement']

            if exist_user(username) == 0:
                print(f"User '{username}' already exists")
            else:
                print(f"Creando a {username}...")
                user = CreateUser(username,password)
                if user.create_user() != 0:
                    print("Error: no se ha podido crear el usuario")
                else:
                    print(f"User {username} created")
                    user.create_password()

def dry_csv(file):
    with open (file, 'r') as file:        
        reader = csv.DictReader(file)
        for row in reader:
            username = get_username(row['nom'],row['cognoms'])
            password = row['data_naixement']
            if exist_user(username) == 0:
                print(f"[DRY] User '{username}' already exists Skipping")
            else:
                print(f"[DRY] user '{username}' created")

class CreateUser:
    def __init__(self,username,password):
        self.username = username
        self.password = password
        
    def create_user(self):
        args = ['useradd','-m','-s','/bin/bash',self.username]
        useradd = subprocess.run(args,text=True,stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return useradd.returncode
    
    def create_password(self):
        text_input=f"{self.username}:{self.password}\n"
        passwd = subprocess.run(['chpasswd'],input=text_input,text=True,stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return passwd.returncode
    
if __name__ == '__main__':
    parse = get_parse()
    args = parse.parse_args()

    if os.geteuid() != 0:
        print("Error: no se puede ejecutar el fichero: permiso denegado")
        exit(1)
    
    if args.file and args.dry:
        dry_csv(args.file)

    elif args.file:
        read_csv(args.file)