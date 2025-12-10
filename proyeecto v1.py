#PROYECTO JUEGO AHORCADO

import random      #Libreria para elegir un palabra aleatoria

#Algoritmo de busqueda linea

def busqueda (palabra, letra) :
    
    for i in range ( len ( palabra )) :

        if palabra [ i ] == letra :

            return True
    return False

#LISTAS DE PALABRAS

p_facil = [ "casa", "gato", "pato", "suma" ]

p_medio = [ "cabeza", "anaconda", "camino", "arboleda" ]

p_dificil = [ "arrachera", "binoculares", "cavernicola", "diligencia" ]

#Lista de imagenes para proyectar


ahorcado = [
    """
           -----
           |   |
               |
               |
               |
       =========
    """,

    """
           -----
           |   |
           O   |
               |
               |
               |
       =========
    """,

    """
           -----
           |   |
           O   |
           |   |
               |
       =========
    """,

    """
           -----
           |   |
           O   |
          /|   |
               |
       =========
    """,

    """
           -----
           |   |
           O   |
          /|\\  |
               |
       =========
    """,

    """
           -----
           |   |
           O   |
          /|\\  |
          /    |
       =========
    """,

    """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
       =========
    """
    ]

# Variable para la palabra y errores

error = 0

#inicio del juego ( lo que saldra en la pantalla de inicio )

print ( " ____ JUEGO DEL AHORCADO ____ " )

print ( " _ SELECCIONA LA DIFICULTAD _ " )

print ( " _________ 1. Facil _________ " )

print ( " _________ 2. Medio _________ " )

print ( " ________ 3. Dificil ________ " )

dificultad = float ( input ( " Selecciona : " ))

#Filtro de la dificultad para diferenciarla y escoger la dificultad

if 0 < dificultad < 4 :

    if dificultad == 1 :
        
        print ( " Elegiste la dificultad facil " )

        palabra = random.choice (p_facil)


    elif dificultad == 2 :
        
        print ( " Elegiste la dificultad media " )

        palabra = random.choice (p_medio)
    
    else :

        print ( " Elegistebla dificultad dificil " )

        palabra = random.choice (p_dificil)

else :
    
    print ( " No existe esa dificultad " )

#Ocultamos la palabra

ocultar = ( [ "_" ] * len ( palabra )  )

#letras que ya usaron 

letras_usadas = [ ]

# INICIA EL JUEGO

print (ahorcado [0] )

print ( " ".join (ocultar) )

#se inicia un bucle para repetir hasta ganar o perder

while True :

    letra = ( input ( "INGRESA TU LETRA : " ))

#revisamos si ya ocupo la letra

    if letra in letras_usadas :
        
        print ("esa letra ya fue usada")
    
        continue

    else :

        letras_usadas.append ( letra )
    

#indicamos hasta que sean los maxiimos errores

    if error  <  (len (ahorcado) - 2) :

# Se hace una busqueda en la palabra para ver si esta y la sustituimos 


        if busqueda ( palabra, letra ) :

            for i in range ( len( palabra )):
    
                if palabra [ i ] == letra :

                    ocultar [ i ] = letra

        else :
    
            error += 1

#Se coloca lo que se vera

        print ( ahorcado [error] )

        print ( " ".join (ocultar) )

        print ( "NUMERO DE ERRORES : ", error )

#vemos si gano o perdio 
        if "_" not in ocultar :

            print ( "Ganaste" )

            break

    else :
        
        print ( ahorcado [ 6 ] )

        print ( " Perdiste " )
 
        print ( "La palabra era", palabra )

        break





