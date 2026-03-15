class Persona:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hola soc {self.name} y tinc {self.age} anys")
    
    def is_adult(self):
        return self.age >= 18

    def __str__(self):
        return f"Persona(name={self.name}, age={self.age})"


if __name__ == '__main__':
    name = input("Introduce un nombre: ")
    age = int(input("Introduce tu edad: "))
    
    persona1 = Persona(name,age)
    persona1.greet()
    print(persona1.is_adult())
    print(persona1)
