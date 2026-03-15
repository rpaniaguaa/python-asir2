'''
crea  un programa que añada, liste y borre libros en un fichero csv previamente creado (~/lib.csv).

### Parámetros ###:
Posicionales:
action:
	add: añade libro
	list: lista los libros. Salida de ejemplo: ID: id - [Title: titulo] - (autor) - 'descripcion'
	remove: borra un libro

id: obligatorio tanto para add como remove, no pueden haber un mismo id en el fichero
titulo: obligatorio para el parámetro add 


opcionales:

-d/ --description DESCRIPTION: descripción libro
-a/--autor AUTOR: indica el autor, si no se especifica, el autor es anonymous
-f/--filter AUTOR: filtra por autor, debe usarse con list

Ejemplo uso: library.py [-h] [-d DESCRIPTION] [-a AUTHOR] [-f FILTER] {add,list,remove} [id] [title]

'''

import argparse
import os
import csv

def get_parse():
    parse = argparse.ArgumentParser()
    parse.add_argument("action",choices=["add","list","remove"])
    parse.add_argument("id",type=int,nargs='?')
    parse.add_argument("title",nargs='?')
    parse.add_argument("-d","--description",default='')
    parse.add_argument("-a","--author",default="anonymous")
    parse.add_argument("-f","--filter")

    return parse

def exists_file(file_path):
    return os.path.isfile(file_path)

def is_id_in_file(file_path,id):
    with open(file_path,'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if int(row['id']) == id:
                return True
    return False

def remake_csv(array,file_path):
    with open(file_path,mode='w',newline='') as file:
        fieldnames=['id','title','author','description']
        writer = csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
        for dic in array:
            writer.writerow({'id':dic['id'],'title':dic['title'],'author':dic['author'],'description':dic['description']})


class Library:
    def __init__(self,id,title,description,author,file_path):
        self.id = id
        self.title = title
        self.description = description
        self.author = author
        self.file_path = file_path
    
    def add_book(self):
        if is_id_in_file(self.file_path,self.id):
            print(f"Error: el id {self.id} ya está en la libreria")
            exit(1)
        with open(self.file_path,mode='a',newline='') as file:
            fieldnames=['id','title','author','description']
            writer = csv.DictWriter(file,fieldnames=fieldnames)
            writer.writerow({'id':self.id,'title': self.title,'author':self.author,'description':self.description})

    def list_library(self):
        with open(self.file_path,'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                print(f"ID: {row['id']} - [Title: {row['title']}] - ({row['author']}) - '{row['description']}'")

    def find_author(self,author):  
        with open(self.file_path,'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['author'] == author:
                    print(f"ID: {row['id']} - [Title: {row['title']}] - ({row['author']}) - '{row['description']}'")

    def remove_book(self,id):
        keep_books=[]
        with open(self.file_path,'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if int(row['id']) != id:
                    keep_books.append(row)

        remake_csv(keep_books,file_path)

if __name__ == '__main__':
    parse = get_parse()
    args = parse.parse_args()
    file_path="./lib.csv"

    book = Library(args.id,args.title,args.description,args.author,file_path)

    if not exists_file(file_path):
        print(f"El fichero {file_path} no existe")
        exit(1)
    
    if args.action == "add":
        if args.id and args.title:
            book.add_book()
        else:
            print("Error: id y titulo obligatorio")

    if args.action == "list":
        if args.filter:
            book.find_author(args.filter)
        else:
            book.list_library()
    
    if args.action == "remove":
        if args.id:
            book.remove_book(args.id)
        else:
            print("Error: no se ha especificado el ID")