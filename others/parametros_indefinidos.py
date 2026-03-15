#Crea una función que permita sumar la cantidad de números que el usuario desee

def suma(*args):
    res=0
    for i in args:
        res += i
    
    return type(args)

print(f"Resultado: {suma(1,2,3,4,5,6,7,8,9,10)}")