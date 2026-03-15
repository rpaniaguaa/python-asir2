import subprocess
import argparse
import os

def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("path_src",type=str)
    parse.add_argument("path_dest",type=str)
    return parse

def is_dir(path_dir):
    return os.path.isdir(path_dir)

def is_file(path):
    return os.path.isfile(path)

def get_date():
    date = subprocess.run(['date','+%Y-%m-%d_%H-%M-%S'],capture_output=True,text=True)
    return date.stdout.strip()

def create_backup(date,path_src,path_dest):
    subprocess.run(['tar','-czvf',f'{path_dest}/data-{date}',path_src],text=True)

if __name__ == '__main__':
    parse = get_parse()
    args = parse.parse_args()
    backup_date = get_date()

    print(args)
    if not is_dir(args.path_src):
        print("Error: Debe asignar el directorio origen.")
    elif is_file(args.path_dest):
        print("Error: el destino debe ser un directorio.")
    else:

        if not is_dir(args.path_dest):
            print(f"Creando {args.path_dest}...")
            os.mkdir(args.path_dest)
            create_backup(backup_date,args.path_src,args.path_dest)
            print("Backup realizado con éxito")
        else:
            create_backup(backup_date,args.path_src,args.path_dest)
            print("Backup realizado con éxito")


        
    
        
        
    
