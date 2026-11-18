#Author: Jose Eduardo Rivera Encinas
#
#

import numpy as np

def Extraer_datos(nombre_archivo):
    
    fechas = []
    precipitacion=[]
    
    with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            encabezado = next(archivo, "fecha,precipitacion_mm")  # Omitir la primera línea
            for linea in archivo:
                linea = linea.strip()
                if linea:
                    partes = linea.split(",")
                    fechas.append(date.fromisoformat(fecha) for fecha in partes[0])
                    precipitacion.append(float(partes[1]))
    return fechas,np.array(precipitacion)
#-----------------------------------------





#----------------
fechas,precipitaciones = Extraer_datos("precipitacion_hermosillo_10_anios 1.csv")

precipitacion=precipitaciones

precipitacion_20mm = np.where(precipitacion >= 20)[0]
print("-"*75)
print("Dias en los que hubo precipitacion con mas de 20mm:")
print(precipitacion_20mm)
for dia in precipitacion_20mm:
    print(f"Fecha: {fechas[dia]} | Precipitacion: {precipitacion_20mm[dia]}")    





