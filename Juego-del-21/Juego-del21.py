#Author:Jose Eduardo Rivera Encinas
#Este programa es el juego del blackjack, al inicio de la partida, tomas 2 cartas, 
#si tu puntuacion es 21 y la del rival no te iguala ganas, de otra manera tomas cartas hasta alcanzar 21 sin pasarte.

import random
#Juego_21

#Estadisticas--
global lose,win,empate

#Juego--
global limite_puntuacion,limite_bot,round,baraja

#Jugador--
global puntuacion_jugador,carta_jugador,carta1,carta2,history

#Bot---
global puntuacion_bot,carta_bot,carta3,carta4,puntuacion_oculta


lose=0
win=0
empate=0

#inicio La BARAJA+++++++++++++++++++++++++
def barajar_R():
    
    valores=[11,2,3,4,5,6,7,8,9,10,10,10,10]
    palos=["♣","♠","♦","♥"]
    
    baraja=[]
    for palo in palos:
        for valor in valores:
            baraja+=[[palo,valor]]
    
    #print(baraja)
    #print(len(baraja))
    random.shuffle(baraja)
    return baraja
    
#fin la baraja------------------

#Inicio Reinicio+++++++
def Reinicio():
    global carta_jugador,puntuacion_jugador,puntuacion_bot,carta_bot,limite_bot,limite_puntuacion,round,puntuacion_oculta,history
    carta_jugador=0
    puntuacion_jugador= 0
    history=[]

    puntuacion_bot = 0
    carta_bot=0
    limite_bot=16

    limite_puntuacion=21#limite del juego normal, cambiado por comodines
    round=True#Indica inicio de ronda si True
    puntuacion_oculta=0   
#Fin Reinicio---------

Reinicio()
baraja=barajar_R()

#Inicio validar_puntuacion()---------
def Validar_puntuacion():
    global puntuacion_jugador,puntuacion_bot,win,lose,empate,history

    if puntuacion_jugador > 21 and 11 in history:
        puntuacion_jugador=puntuacion_jugador-10

    if round == True:
        if puntuacion_jugador == 21 and not puntuacion_bot == 21:
            print("Has ganado, blackjack")
            win+=1
            Reinicio()
            return True
    
        if puntuacion_jugador == 21 and puntuacion_bot == 21:
            print("Han empatado con blackjack")
            empate+=1
            Reinicio()
            return True
    
    if puntuacion_jugador > 21:
        print("Te has pasado de 21")
        lose+=1
        return True
    
#Fin validar_puntuacion()------

#Inicio SacarCarta
def Sacar_Carta():
    global carta1,carta2,puntuacion_jugador,baraja,history
    #Inicio carta obtenida_jugador
    carta1=baraja.pop()

    history+=[(carta1)]
    
    if int(carta1[1]) == 1 and puntuacion_jugador <10:
        carta1[1]=11
    puntuacion_jugador+= int(carta1[1])
    
    if round == True:
        carta2=baraja.pop()

        history+=[(carta2)]
        
        if int(carta2[1]) == 1 and puntuacion_jugador <10:
            carta2[1]=11
            
        puntuacion_jugador+=int(carta2[1])
    #fin carta obtenida_Jugador    
#Fin SacarCarta

#Inicio Carta_bot()+++++++++
def Carta_bot():
    global carta3,carta4,baraja,puntuacion_bot,round,limite_bot,puntuacion_oculta
    
    if puntuacion_bot < limite_bot:
        carta3=baraja.pop()
        #print(carta3)
        
        if int(carta3[1]) == 1 and puntuacion_bot <10:
            carta3[1]=11
            
        puntuacion_oculta+=int(carta3[1])
        puntuacion_bot+=int(carta3[1])
    
    if round == True:
        carta4=baraja.pop()
        #print(carta4)
        
        if int(carta4[1]) == 1 and puntuacion_jugador <10:
            carta4[1]=11
        
        puntuacion_bot+=int(carta4[1])
        
#Fin Carta_bot()--------------


#Inicio comodines(not finished)
def Comodines():
    
    try:
        print("Reglas para seleccionar tu comodin\n1.No puede quedar vacio\n2.Debe ser un numero entero\n3.Debe ser una de las opciones presentadas")
        comodines_opcion=int(input("Seleccione su comodin a utilizar:"))
        
        #if comodines_opcion >  or comodines_opcion <
        
    except ValueError:
        print("ERROR:Valor inesperado, se espera un valor entero entre ")
    
    match comodines_opcion:
        
        #Comodin 1-Aumentar limite
        case 1:
            
            limite_puntuacion+=2
            limite_bot+=1
            print("El limite ha sido aumentado")
            
        #case 2:
            
        #case 3:
            
        #case 4:

#Fin comodines()



#Inicio pasar()
def Pasar():
    global puntuacion_jugador,puntuacion_bot,lose,win,empate,limite_bot
    
    while puntuacion_bot <limite_bot:
        Carta_bot()
    
    if puntuacion_jugador == puntuacion_bot:
        print("Han quedado en empate")
        empate+=1
        
    if puntuacion_jugador > puntuacion_bot and puntuacion_bot < 21 or puntuacion_bot > 21:
        print(f"Has ganado con una puntuacion de: {puntuacion_jugador}")
        win+=1
        
    if puntuacion_bot > puntuacion_jugador and puntuacion_bot <= 21:
        print(F"Has perdido con una puntuacion de: {puntuacion_jugador}")
        lose+=1
    print(f"Puntuacion del dealer: {puntuacion_bot}")
#Fin pasar()



#Inicio Juego general
print("Bienvenido al juego del 21")

opcion=0
 
while True:

    while True and round == True:
        print("-"*50)
        Jugar_decicion = input("Desea jugar al juego del 21? S/N: " if opcion == 0 else "Desea volver a jugar al juego? S/N: ")
        Jugar_decicion = Jugar_decicion.upper()
        
        if Jugar_decicion != 'S' and Jugar_decicion != 'N':
            print("ERROR: Valor inesperado recibido, se espera S o N")
            continue
        break
      
    if Jugar_decicion =="N":
        opcion=4
        break
    
    if round==True:
        
        Sacar_Carta()
        print("-"*50)
        print(f"Primera carta: {carta1}")
        print(f"Segunda carta: {carta2}")
        Carta_bot()
        #puntuacion_jugador=21
        if Validar_puntuacion() == True:
            Reinicio()
            opcion=1
            continue
        round=False
    
    
    try:
        print(f"Historial de cartas: {history}")
        print(F"Puntuacion total: {puntuacion_jugador}\n","-"*50)
        
        print(F"Puntuacion del dealer (1 carta oculta): {puntuacion_oculta}\n","-"*50)
        
        print("Que opcion desea escoger?")
        print(F'{"1.Sacar carta":20}',end ="\t")
        print(F'{"2.Comodines":20}',end = "\t")
        print(F'{"3.Pasar":20}',end = "\t" )
        print(F'{"4.Salir":20}')
            
        opcion = int(input("Su opcion: "))
        print("-"*50)

    except ValueError:
        print("ERROR:Valor inesperado [1,4]\n", "-"*50)
        continue

    match opcion:
        case 1:
            
            Sacar_Carta()
            print(f"Carta obtenida:{carta1}")
            
            if Validar_puntuacion() == True:
                Reinicio()
                continue
            
            
            print(puntuacion_jugador,puntuacion_bot)
        case 2:
            print("-"*50,"\nComodines no terminados")
            # Comodines()
                    
        case 3:
            Pasar()
            
            Reinicio()
            baraja=barajar_R()
            
        case 4:
            break
    
if opcion==4:
    print("-"*50,"\nGracias por jugar")
    print( F"Partidas ganadas:{win}"if win>0 else "")
    print( F"Partidas perdidas:{lose}"if lose>0 else "")
    print( F"Partidas empatadas:{empate}"if empate>0 else "")

    
#Fin Juego general
    #fin code :(
