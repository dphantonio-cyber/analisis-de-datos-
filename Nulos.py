import pandas as pd
Datos = {
    'Nombre': ['Ana', 'Carlos', 'María', 'Juan', None, 'Laura', 'Pedro', 'Sofía', 'Miguel', 'Elena'],
    'Edad': [25, 32, None, 45, 29, 31, None, 28, 35, 27],
    'Ciudad': ['Bogotá', 'Medellín', None, 'Cali', 'Villavicencio', None, 'Barranquilla', 'Cali', 'Bogotá', None],
    'Departamento': ['Ventas', None, 'IT', 'Ventas', 'RH', 'IT', None, 'Marketing', 'IT', 'Marketing'],
    'Fecha_Contratacion': pd.to_datetime(['15-01-2020', '20-05-2018', None, '10-11-2015', '05-03-2019', 
                                        '15-07-2021', '01-12-2017', None, '20-08-2016', '28-02-2022']),
    'Salario': [30000, 45000, 38000, None, 52000, 41000, 36000, None, 48000, 43000]
}

df = pd.DataFrame(Datos)
print

# IDENTIFICAR VALORES NULOS
print(" IDENTIFICAR VALORES NULOS")
print (df.isnull()) #df.isnull = METODO PARA  se utiliza para detectar valores nulos (vacíos o faltantes) en un DataFrame.
print("♣"*100)

#MOSTAR  INFORMACION DE NUESTRO DataFrome con valores nulos
print("DataFrame con información: ")
print(df.info())
print("♣"*100)

#IDENTIFICAR VALORES NULOS
print("Cantidad de nulos en cada columna: ")
print(df.isnull().sum())
print("♣"*100)

print("Elimina los valores nulos:")  
print(df.dropna) #MEDOTO dropna: se utiliza para eliminar filas o columnas que contienen valores nulos  
print("♣"*100)

print("Elimina los valores nulos:")  
print(df.dropna(axis=1))
print("♣"*100)

print("Elimina los valores nulos:")        
print(df.dropna(how="all", inplace=True)) # coja todos los valores nulos y los remplace por..
print("♣"*100)

"""print("Reemplazar  valores nulos con valor específico: ")
df["Edad"]=df["Edad"].fillna(0) # solo para rellenar VALORES nulos
print(df[["Nombre","Edad"]].head())  #Metodo head: para mostrar las primeras filas de un DataFrame.
print("♣"*100)"""

print("Reemplazar valores nulos con valor promedio: ")
Promedio=df["Salario"].fillna(df["Salario"].mean())
print(Promedio)

print("Reemplazar valores nulos con valor de la media: ")
Mediana=df["Salario"].fillna(df["Salario"].median())
print(Mediana)
print("♣"*100)

print("Reemplazar valores nulos con valor de la mode: ")
df["Salario"]=df["Salario"].fillna(df["Salario"].mode())
print(df[["Nombre","Salario"]].head())
print("♣"*100)

df["Edad"]=df["Edad"].interpolate()
print(df)

print("♣"*130)
#EJEMPLO BOOTCAMP
