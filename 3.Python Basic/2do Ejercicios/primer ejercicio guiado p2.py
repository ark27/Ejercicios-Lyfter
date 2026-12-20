print("---Simulador de Ahorro---")
name=input("Ingrese su nombre: ")
monthly_savings=float(input("¿Cuánto dolares ahorras al mes? "))
months=int(input("¿Cuántos meses deseas ahorrar? "))
total = 0
for month in range(1, months + 1):
    total = total + monthly_savings
    print(f"Mes {month}: total acumulado seria= {total} dolares")
print(f"{name}, en {months} meses habrás ahorrado: {total}")