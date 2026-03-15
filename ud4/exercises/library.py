
class Book:# esta clase solo va a almacenar atributos para usarlos en la clase Library
    def __init__(self,isbn,title,year):
        self.isbn = isbn
        self.title = title
        self.year = year


class Library:
    def __init__(self):
        self.books_arr = []

    def add_book(self,book_instance):
        if isinstance(book_instance, Book):
            self.books_arr.append(book_instance)
    
    def books(self):
        show_titles = []
        for book in self.books_arr:
            show_titles.append(book.title)
        return show_titles
    
    def print_books(self):
        for book in self.books_arr:
            print(f"{book.isbn}: {book.title} ({book.year})")
    
    def remove_books(self,isbn_to_del):
        for book in list(self.books_arr):# copia temporal del array para itinerar de forma segura
            if book.isbn == isbn_to_del:
                self.books_arr.remove(book)
                return True
        return False
                

def menu():
    print("1.Afegir un nou llibre.")
    print("2.Eliminar un llibre existent per ISBN.")
    print("3.Mostrar els llibres existents.")
    print("4.Salir")

biblioteca = Library()

menu()
opcion = int(input("[1-4]->  "))
while opcion:
    match (opcion):
        case 1:
            isbn = int(input("Introduce el isbn: "))
            title = input("Introduce el título del libro: ")
            year = int(input("Introduce el año de publicación: "))

            libro = Book(isbn,title,year)
            biblioteca.add_book(libro)
            print("El libro se ha añadido correctamente")
        
        case 2:
            print()
            isbn = int(input("Introduce el isbn: "))

            if biblioteca.remove_books(isbn):
                print("El libro se ha eliminado con correctamente")
            else:
                print(f"No se a encontrado el isbn: {isbn}")
        
        case 3:
            print()
            biblioteca.print_books()
        
        case 4:
            print()
            print("Adiós :)")
            break

        case _:
            print()
            print("Error: opción no válida")
    print()
    menu()
    opcion = int(input("[1-4]->  "))

    
