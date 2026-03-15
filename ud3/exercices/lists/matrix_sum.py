def create_matrix(filas,columnas):
    matrix = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            num = int(input(f"[{i}][{j}]: "))
            fila.append(num)

        matrix.append(fila)
    return matrix

def read_matrix(matrix):
    for fila in range(len(matrix)):
        for columna in range(len(matrix[fila])):
            print(matrix[fila][columna],end=" ")
        print()

def sum_matrix(matrix1,matrix2):
    suma_matrix = []
    for fila in range(len(matrix1)):
        add_suma = []
        for columna in range(len(matrix1[fila])):
            suma = matrix1[fila][columna] + matrix2[fila][columna]
            add_suma.append(suma)

        suma_matrix.append(add_suma)
    
    return suma_matrix
 
if __name__ == '__main__':

    filas = int(input("Introduce número filas: "))
    columnas = int(input("Introduce número columnas: "))

    print("Matriz 1:")
    matrix1 = create_matrix(filas,columnas)
    print("Matriz 2:")
    matrix2 = create_matrix(filas,columnas)

    print("Matriz 1:")
    read_matrix(matrix1)
    print("Matriz 2:")
    read_matrix(matrix2)
    
    print("Suma:")
    added_matrix = sum_matrix(matrix1,matrix2)
    read_matrix(added_matrix)


