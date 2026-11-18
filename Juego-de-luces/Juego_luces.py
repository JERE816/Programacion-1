#Author:Jose Eduardo Rivera EnScinas
#Juego de luces 1D

import numpy as np
import random

global luces,luz,select,opcion,win,intentos

intentos=0
win=0
opcion="S"
luces=np.array([False,False,False,False,False,False,False,False,False,False])
luz=np.array([False,False,False,False,False,False,False,False,False,False])
select=[False,False,False,False,False,False,False,False,False,False]

#---------------------------
def Random():
    global luces
    
    for i in range(1,5):
        r=random.randint(1,10)
        r=r-1
        if r > 1:
            luz[r-1]=True
        if r < 9:
            luz[r+1]=True
            
        luz[r]=True
        
        Estado()
#-------------------------

#-------------------------
def Victoria():
    global luces,opcion,intentos
    
    for l in range(len(luces)):
        if luces[l]==False:
            return
    print("-"*50)
    print(f"Intentos: {intentos}")
    print("Has ganado")
    Random()
    intentos=0
    
    while True:
        
        opcion=input("¿quiere volver a jugar?: ")
        
        opcion=opcion.upper()
        
        if opcion != "S" and opcion !="N":
            print("ERROR:Se esperan los caracteres S o N")
            continue
        else:
            break
#-----------------------------

def Estado():
    global luces,select,luz
    
    select=np.logical_or(select,luz)
    #print(f"Seleccion:{select}\n")
    
    luces=np.logical_xor(luces,select)
    #print(f"luces:{luces}")
    
    #select=[False,False,False,False,False,False,False,False,False,False]
    select=np.logical_xor(select,select)
    luz=np.logical_xor(luz,luz)
    #print(F"Select or:{select}")
    Victoria()
    
#---------------
            
#+++++++++++++++++++++
def Luces(r):
    global intentos
    #luces=np.array([False,False,False,False,False,False,False,False,False,False])
    
    intentos+=1
    #for i in range(1,5):
        #r=random.randint(2,9)
    r=r-1
    if r >= 1:
        luz[r-1]=True
    if r < 9:
        luz[r+1]=True
        
    luz[r]=True
        
    Estado()
    
#-----------------------
Random()

while True:
    print("-"*50)
    if opcion == "N":
        break
    
    
    try:
        print(f"Intentos: {intentos}")
        print("-"*50)
        print("Luces prendidas:", end="")
    
        for l in range(len(luces)-1):
            print(f" {l+1}-●," if luces[l] == True else f" {l+1}-○,", end="")
        print(" 10-●." if luces[9]==True else " 10-○.")
    
        numero=int( input("Ingrese el espacio a seleccionar: ") )
        if numero > 0 and numero < 11:
            Luces(numero)
        
        else:
            print("-"*50)
            print("ERROR:Se espera un numero entero entre 1 y 10")
    
    except ValueError:
        print("-"*50)
        print("ERROR:Se espera un numero entero entre 1 y 10")



print("Gracias por jugar.")
print(f"Partidas ganadas: {win}")




    








