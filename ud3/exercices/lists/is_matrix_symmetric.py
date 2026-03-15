from matrix_sum import read_matrix

def create_matrix(num):
    matrix = []
    for i in range(num):
        fila = []
        for j in range(num):
            n = int(input(f"[{i}][{j}]: "))
            fila.append(n)

        matrix.append(fila)
    return matrix

def is_symmetric(matrix):
    
    for i in range(num):
        for j in range(i + 1, num): 
            if matrix[i][j] != matrix[j][i]:
                return False
    return True

if __name__ == '__main__':
    num = int(input("Introdueix el nombre de files/columnes: "))
    matrix = create_matrix(num)
    print("Matriu")
    read_matrix(matrix)

    if is_symmetric(matrix):
        print("La matriu és simétrica")
    else:
        print("La matriu NO és simétrica")


