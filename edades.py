# Programa para calcular el promedio de edades de 6 alumnos

edades = []
numero_alumnos = 6

print("Ingrese las edades de los 6 alumnos:")
for i in range(numero_alumnos):
    edad = int(input(f"Edad del alumno {i+1}: "))
    edades.append(edad)

promedio = sum(edades) / numero_alumnos

print(f"\nEdades ingresadas: {edades}")
print(f"Promedio de edades: {promedio:.2f}")
