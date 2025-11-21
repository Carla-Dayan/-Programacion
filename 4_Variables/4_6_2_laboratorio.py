2. Ejercicios para el tipo de dato float (decimal)
Empresa: "AquaPure" — Purificadora de agua
Situación:
El laboratorio debe registrar la cantidad de litros purificados en distintos tanques.
Ejercicio:
Pide al usuario:
Litros purificados en el tanque A
Litros purificados en el tanque B
Objetivo:
Calcular la producción total con decimales.

litros_tanque_a =input("ingrese los litros purificados en el tanque a: ")
litros_tanque_a =float(tanque_a)
litros_tanque_b =input("ingrese los litros purificados en el tanque b: ")
litros_tanque_b =float(tanque_b)
total_produccion = tanque_a + tanque_b
print("produccion total de litros purificados",total_produccion)