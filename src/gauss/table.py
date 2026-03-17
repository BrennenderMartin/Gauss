#import pandas as pd
"""
import pandas as pd

columns = ["a", "b", "c", "l"]
df = pd.DataFrame({
        columns[0]: [2, 1, 1],
        columns[1]: [2, 2, 1],
        columns[2]: [3, 2, 4],
        columns[3]: [75, 50, 50]
    },
    index = [1, 2, 3]
)
df = pd.DataFrame({
        columns[0]: [3, -2, 2],
        columns[1]: [-3, 3, -2],
        columns[2]: [-4, 3, -2],
        columns[3]: [6, -5, 6]
    },
    index = [1, 2, 3]


def Zeilenstufenform(df):
    df = ZeileZweiMitZwei(df)
    df = ZeileDreiMitEiner(df)
    print(Loesungen(df))
    return df

def ZeileZweiMitZwei(df):
    factor = df.at[2, "a"] / df.at[3, "a"]
    
    for item in columns:
        if factor < 1:
            df.at[2, item] -= (factor ** -1) * df.at[3, item]
        else:
            df.at[2, item] -= factor * df.at[3, item]
    
    return df

def ZeileDreiMitEiner(df):
    factorA = df.at[3, "a"] / df.at[1, "a"]
    factorB = df.at[3, "b"] / df.at[1, "b"]
    
    if factorA == factorB:
        factor = factorA
    
    if factor < 1:
        factorInv = factor ** -1
        for item in columns:
            df.at[3, item] = factorInv * df.at[3, item] - df.at[1, item]
    else:
        for item in columns:
            df.at[3, item] = factor * df.at[3, item] - df.at[1, item]
    return df

def Loesungen(df):
    c = df.at[3, "l"] / df.at[3, "c"]
    b = (df.at[2, "l"] - c * df.at[2, "c"]) / df.at[2, "b"]
    a = (df.at[1, "l"] - c * df.at[1, "c"] - b * df.at[1, "b"]) / df.at[1, "a"]
    
    return [a, b, c]

print(f"{df}\n{Zeilenstufenform(df)}")
"""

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
    print(df)
    df = ZeileDreiMitEiner(df)
    df.append(Loesungen(df))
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

def Loesungen(df):
    c = df[2][3] / df[2][2]
    b = (df[1][3] - c * df[1][2]) / df[1][1]
    a = (df[0][3] - c * df[0][2] - b * df[0][1]) / df[0][0]
    
    return [a, b, c]

print(second_df)
new_df = Zeilenstufenform(second_df)
print(f"{second_df=}\n{new_df=}")

"""
data = pd.DataFrame(original_df)
data.to_csv("Table.csv")"""