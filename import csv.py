import csv
import pandas as pd
pd.set_option('display.max_rows', None)

# with open("C:/Users/arrie/Documents/Universidad/8_semestre/HD/archivo.csv", mode='r', encoding='utf-8') as archivo_csv:
#     lector =csv.reader(archivo_csv)
#     for fila in lector:
#         print(fila)

df=pd.read_csv("C:/Users/arrie/Documents/Universidad/8_semestre/HD/archivo.csv")
print(df.head())
ordenado=df.sort_values(by="materia",ascending=True)
print(ordenado)

promedio=ordenado.groupby("materia")["calificacion"].mean()
print(promedio)

reprobados=df[df["calificacion"]<6.0]
conteo_reprobados=reprobados["materia"].value_counts()
print(conteo_reprobados)

materia_lider=conteo_reprobados.idxmax()
total_reprobados=conteo_reprobados.max()
print(f"La materia con más reprobados {materia_lider} con total de reprobados {total_reprobados}")


tendencias=df.groupby(["materia","semestre"])["calificacion"].mean().reset_index()
for materia in tendencias["materia"].unique():
    datos_materia=tendencias[tendencias["materia"]==materia]
    print(f"\n Materia: {materia}")

    for _, fila in datos_materia.iterrows():
        print(f" Semestre {fila["semestre"]}: Promedio {fila["calificacion"]:.2f}")
    
    if len(datos_materia)>1:
        primero=datos_materia.iloc[0]["calificacion"]
        ultimo=datos_materia.iloc[-1]["calificacion"]
        diferencia=ultimo-primero

        estado=" Mejora" if diferencia>0 else "Descenso"
        print(f" Estado: {estado} ({diferencia:+.2f} puntos de cambio)")