import pandas as pd

original_df = [
    [2, 2, 3, 75],
    [1, 2, 2, 50],
    [1, 1, 4, 50]
]

def Zeilenstufenform(df):
    df = ZeileZweiMitZwei(df)
    df = ZeileDreiMitEiner(df)
    df.append(Loesungen(df))
    return df

def ZeileZweiMitZwei(df):
    factor = df[1][0] / df[2][0]

    for item in range(4):
        if factor < 1:
            df[1][item] -= (factor ** -1) * df[2][item]
        else:
            df[1][item] -= factor * df[2][item]
    
    return df

def ZeileDreiMitEiner(df):
    factorA = df[2][0] / df[0][0]
    factorB = df[2][1] / df[0][1]
    
    if factorA == factorB:
        factor = factorA
        
        if factor < 1:
            factorInv = factor ** -1
            for i in range(4): df[2][i] = factorInv * df[2][i] - df[0][i]
        else:
            for i in range(4): df[2][i] = factor * df[2][i] - df[0][i]
    else:
        if factorA < 1:
            factorAInv = factorA ** -1
            for i in range(4):
                df[2][i] = factorAInv * df[2][i] - df[0][i]
        else:
            for i in range(4):
                df[2][i] = factorA * df[2][i] - df[0][i]
        
        factorC = df[2][1] / df[0][1]
        for item in range(4):
            if factorC < 1:
                df[1][item] -= (factorC ** -1) * df[2][item]
            else:
                df[1][item] -= factorC * df[2][item]
    return df

def Loesungen(df):
    c = df[2][3] / df[2][2]
    b = (df[1][3] - c * df[1][2]) / df[1][1]
    a = (df[0][3] - c * df[0][2] - b * df[0][1]) / df[0][0]
    
    return [a, b, c]

print(original_df)
new_df = Zeilenstufenform(original_df)
print(f"{original_df}\n{new_df}")
"""
data = pd.DataFrame(original_df)
data.to_csv("Table.csv")"""