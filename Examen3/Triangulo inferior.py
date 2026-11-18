#Author: Jose Eduardo Rivera Encinas

import numpy as np
import random

def Random_n():
    """Devuelve un valor aleatorio entre 4 y 12
    """
    n=random.randint(4,12)
    return n
#------------
def Matriz(n):
    """Crea una matriz mediante un valor
    
    """
    Matriz=np.full((n , n), '0', dtype="U1")
    return Matriz
#-------------
def Mostrar(matriz):
    """Muestra las filas de una matriz
    
    
    """
    for fila in range(n):
        print(matriz[fila])
#-----------------------------
def triangulos(matriz):
    """Modifica una matriz, añade una diagonal y un triangulo bajo ella
    
    """
    for fila in range(n):
        for columna in range(n):
            if columna == fila:
                matriz[fila,columna]= '\\'
            elif fila-columna >= 1:
                matriz[fila,columna]= '*'
    return matriz
#----------------
def Writer(matriz):
    """Escribe un archivo
    
    """
    with open("triangulo_inferior.txt", "w", encoding="utf-8") as archivo:
        
        for fila in range(n):
            for columna in range(n):
                if columna < n-1:
                    archivo.write(f"{matriz[fila,columna]}", end=" ")
                elif columna == n-1:
                    archivo.write(f"{matriz[fila,columna]}")
        
    
    
#-----------------------
n=Random_n()

matriz= Matriz(n)

Mostrar(matriz)
print("-"*75)
triangulos(matriz)

Mostrar(matriz)
#print(f"NUMERO:{n}")

print("-"*75)
for fila in range(n):
    for columna in range(n):
        if columna < n-1:
            print(f"{matriz[fila,columna]}", end=" ")
        elif columna == n-1:
            print(f"{matriz[fila,columna]}")
