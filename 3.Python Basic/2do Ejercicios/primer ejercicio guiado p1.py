print("---Clasificador de Nivel Gamer---")
name=input("Ingrese su nombre: ")
hour=int(input("¿Cuántas horas llevas jugando? "))
is_competitive=input("¿Juegas de manera competitiva? (si/no) ")
if hour<10:
    category="Novato 🟢"
    message="Welcome to the world of gaming,"
elif hour<50:
    category="Casual 🔵"
    message="Ya le estas agarrando el ritmo"
elif hour<200:
    category="Gamer 🟣"
    message="Definitivamente sabes lo que haces"
elif hour>=200 and is_competitive=="si":
    category="Pro 🔴"
    message="Eres una leyenda viviente"
else:
    category="Gamer Avanzado 🟡"
    message="Eres un jugador experimentado, pero aun no entras en competitivo"
print(f"{name}, tu categoria es: {category}")
print(message)