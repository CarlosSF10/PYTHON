parcial1 = float (input("Introduce la nota del parcial 1: "))

parcial2 = float (input("Introduce la nota del parcial 2: "))

parcial3 = float (input("Introduce la nota del parcial 3: "))

examen = float (input("Introduce la nota del examen final: "))

trabajo = float (input("Introduce la nota del trabajo final: "))

promedioParcial = (parcial1 + parcial2 +parcial3) /3

nota = (promedioParcial * 0.55) + (examen * 0.30) + (trabajo * 0.15)

print("el promedio de sus parciales es:", promedioParcial)
print("su nota final es:", nota)