jugadores = ["Juan","Ana","Luis","Erick"]
scores = [20,75,90,40]

for i in range(len(jugadores)):
    print(f"El jugador {jugadores[i]} tiene un puntaje de {scores[i]}")

# Imprimir el nombre del jugador con el puntaje más alto y menos puntaje
max_score = max(scores)
min_score = min(scores)
max_index = scores.index(max_score)
min_index = scores.index(min_score)
print(f"Jugador con mayor puntaje: {jugadores[max_index]} con {max_score} puntos")
print(f"Jugador con menor puntaje: {jugadores[min_index]} con {min_score} puntos")
