import pandas as pd
data = {
    "Nombre":["ANA", "LUIS", "CARLOS", None], #none ausencia de valor
    "Edad":[23, None, 29, 30],
    "Ciudad":["BOGOTA", "MEDELLIN", "None", "CALI"]
}
df = pd.DataFrame(data)
print("Datos Originales: ")
print(df)

#CONTAR VALORES NULOS
print("\nValores nulos por columna: ")
print(df.isnull().sum())

#REEMPLAZAR VALORES NULOS EN LA "EDAD" CON LA MEDIA
df["Edad"] = df["Edad"].fillna(df["Edad"].mean())

#REEMPLAZAR VALORES NULOS EN "CIUDAD" CON VALOR FIJO
df["Ciudad"] = df["Ciudad"].fillna("DESCONOCIDO")

#ELIMINAR FILAS CON VALORES NZULOS EN "NOMBRE"
df = df.dropna(subset=["Nombre"]) #dropna. subset : Eliminar filas que tengan valores nulos solo en las columnas indicadas.

print("\nDatos Limpios: ")
print(df)