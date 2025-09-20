import pandas as pd
Frutas=pd.DataFrame({
    "Productos":["Manzanas","Peras","Bananas","Naranjas"],
    "Precio":[2.5,3.0,1.8,2.2],
    "Cant_Vendida":[100,150,200,80],
    "Mes":["Enero","Enero","Febrero","Febrero"]                           
   })
print(Frutas)
print("♥"*100)
# Selecciona solo  la fila donde el mes sea enero:
solo_enero_df = Frutas[Frutas["Mes"] == "Enero"] ## solo seleccionar un columna 
print("♥"*100)
# Selecciona las columnas "producto" y "cantidad vendida":
selección = Frutas[["Productos","Cant_Vendida"]]
print(selección)
print("♥"*100)
#Modifica la columna "precio" incrementando un 10% en todos los valores:
Frutas["Precio"] = Frutas["Precio"] * 1.10
print(Frutas[["Productos", "Precio"]])
print("♥"*100)
#   Crea una nueva columma llamada "Ingresos" que calcule el ingreso total del producto(Precio x Cantidad Vendida)
Frutas["Ingresos"] = Frutas["Precio"] * Frutas["Cant_Vendida"]
print(Frutas)
