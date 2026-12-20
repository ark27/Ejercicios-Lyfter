print ("---Evaluacion de notas---")
notes_qty = int(input("Cuantas materias llevo el estudiante: "))
approved_qty = 0
approved_sum = 0
average = 0
failed_qty = 0
failed_sum = 0

for counter in range(1, notes_qty+1):
    score = float(input(f"ingrese la nota {counter}: "))
    average = average + score
    if score >= 70:
        approved_qty = approved_qty + 1
        approved_sum = approved_sum + score
    elif score<70:
        failed_qty = failed_qty + 1
        failed_sum = failed_sum + score
if failed_qty == 0:
    failed_avg = 0
else:
    failed_avg = failed_sum / failed_qty
if approved_qty == 0:
    approved_avg = 0
else:
    approved_avg = approved_sum / approved_qty 
print("Esta es la evaluacion final del estudiante: ")
print(f"Cantidad de notas aprobadas (igual o arriba de 70): {approved_qty}")
print(f"Cantidad de notas reprobadas (menor de 70): {failed_qty}")
print(f"Promedio total de notas: {average / notes_qty}")
print(f"Promedio total de las notas aprobadas: {approved_avg}")
print(f"Promedio total de las notas reprobadas: {failed_avg}")

