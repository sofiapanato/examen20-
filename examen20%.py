notas = [
    [15,18,12], #45, 15
    [10,14,16], #40, 13,3
    [19,20,18], #57, 19 
    [8,12,11]   #31, 10,3
]

total = 0
mejorpromedio = 0
mejorestudiante = 0

for i in range (4):
  suma = notas[i][0] + notas[i][1] + notas[i][2]
  total = total + suma
  promedio = int(suma/3)
  if promedio > mejorpromedio:
      mejorpromedio =+ promedio
      mejorestudiante =+ i+1
  if promedio >= 10:
      print(f"Estudiante {i+1}: Promedio = {promedio} -> APROBADO")
  elif promedio < 10:
      print(f"Estudiante {i+1}: Promedio = {promedio} -> REPROBADO")
 
promediototal = int(total/12)
print(f"Mejor Estudiante: {mejorestudiante} con promedio {mejorpromedio}")
print(f"el promedio general del curso es {promediototal}")  