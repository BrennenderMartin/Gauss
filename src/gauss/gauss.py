
original_df = [
    [2, 2, 3, 75], #0
    [1, 2, 2, 50], #1
    [1, 1, 4, 50]  #2
]
second_df = [
    [3, -3, -4, 6],
    [-2, 3, 3, -5],
    [2, -2, -2, 6]
]

def Zeilenstufenform(df):
    df = ZeileZweiMitZwei(df)
    df = ZeileDreiMitEiner(df)
    return df

def loop(matrix, toEdit, Editer, pos):
    factor = matrix[toEdit][pos] / matrix[Editer][pos]
    for i in range(4):
        if factor < 1:
            matrix[toEdit][i] = (factor ** -1) * matrix[toEdit][i] - matrix[Editer][i]
        else:
            matrix[toEdit][i] = factor * matrix[toEdit][i] - matrix[Editer][i]
    return matrix

def ZeileZweiMitZwei(matrix):
    return loop(matrix, 1, 2, 0)

def ZeileDreiMitEiner(matrix):
    matrix = loop(matrix, 2, 0, 0)
    if not (matrix[2][0] == 0 and matrix[2][1] == 0):
        matrix = loop(matrix, 2, 1, 1)
    return matrix

def Loesungsform(matrix):
    matrixZeilenstufenform = Zeilenstufenform(matrix)
    
    matrix_xxx_0x0_00x = loop(matrixZeilenstufenform, 1, 2, 2)
    matrix_xx0_0x0_00x = loop(matrix_xxx_0x0_00x, 0, 1, 1)
    matrix             = loop(matrix_xx0_0x0_00x, 0, 2, 2)

    for i in range(3): 
        for j in range(4):
            factor = matrix[i][i]
            matrix[i][3 - j] = matrix[i][3 - j] / factor

    return matrix

def Loesungen(df):
    c = df[2][3] / df[2][2]
    b = (df[1][3] - c * df[1][2]) / df[1][1]
    a = (df[0][3] - c * df[0][2] - b * df[0][1]) / df[0][0]
    
    return [a, b, c]

def main(df):
    df = Loesungsform(df)
    #df.append(Loesungen(df))
    return df

print(f"{original_df}\n{Loesungsform(original_df)}")
