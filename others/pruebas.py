class Calculadora:
    def __init__(self,n1,n2):
        self.n1 = n1
        self.n2 = n2

    def suma(self):
        return self.n1+self.n2
    def resta(self):
        return self.n1-self.n2
    def multi(self):
        return self.n1*self.n2
    def divi(self):
        return self.n1/self.n2
        

num1=int(input("Introduce un número: "))
num2=int(input("Introduce otro número: "))
signos = input("Introduce uno de estos signos [+ - * /]: ")

valores = Calculadora(num1,num2)
while signos not in ['+', '-', '*', '/']:
 signos = input("Introduce uno de estos signos [+ - * /]: ")

match (signos):
    case '+':
        print(f"{num1} + {num2} = {valores.suma()}")
    case '-':
        print(f"{num1} - {num2} = {valores.resta()}")
    case '*':
            print(f"{num1} * {num2} = {valores.multi()}")
    case '/':
        try:
            print(f"{num1} / {num2} = {valores.divi()}")
        except ZeroDivisionError:
            print("Error: No se puede dividir entre 0")
    
    case _:
        print('Error: signo inválido')
