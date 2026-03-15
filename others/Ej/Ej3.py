'''
Solución:
def maximo(*args):
    count = len(args)-1
    max=args[0]
    for num in range(len(args)):
        if count != 0:
            if max > args[num+1]:
                count -=1
            else:
                max=args[num+1]
                count -=1
        else:
            break
            

    return max'''

#solución más óptima
def maximo(*args):
    if not args:
        raise ValueError("Debe pasarse al menos un número.")

    max = args[0]
    for num in args[1:]:
        if num > max:
            max = num
    return max

print(f"El mayor de todos es: {maximo(2,3,3,1,5,55,6,7,0,)}")
