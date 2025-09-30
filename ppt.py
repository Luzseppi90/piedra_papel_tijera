nombre1 = input("como se llama el jugador1?")
nombre2 =  input("como se llama el jugador 2?")

jugador1=input("HOLA giJUGADOR 1! ¿QUE ELIGES? ¿PIEDRA, PAPEL O TIJERA?: ")
jugador2=input("HOLA JUGADOR 2! ¿QUE ELIGES? ¿PIEDRA, PAPEL O TIJERA?: ")

if jugador1==jugador2:
    print("ha sido un empate")
elif (jugador1=="piedra" and jugador2=="tijeras") or (jugador1=="papel" and jugador2=="piedra") or (jugador1 == "tijeras" and jugador2 =="papel"):
    print("ha ganado ", nombre1)
else:
    print("ha ganado ", nombre2)