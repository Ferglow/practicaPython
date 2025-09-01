import datetime
from tabulate import tabulate # Se importa la libreria tabulate

usuarios = []

while True:  # Bucle principal para múltiples usuarios
    nombre = input("¿Cómo te llamas? ")

    # Bucle para validar edad correctamente
    while True:
        try:
            edad = int(input("¿Cuántos años tienes? "))

            # Validaciones
            if edad < 0 or edad >= 500:
                print("Edad no válida. Intenta de nuevo.")
                continue  # vuelve a pedir edad
            break  # edad correcta → salimos del bucle de validación

        except ValueError:
            print("Por favor, ingresa un número válido para la edad.")

    # Año actual
    anio_actual = datetime.datetime.now().year

    # Determinar mensaje
    if edad >= 100:
        mensaje = f"Hola {nombre}, ¡woow! Ya tienes {edad} años. Eres un crack de la vida!"
    elif edad < 18:
        mensaje = f"Hola {nombre}, tiene {edad} años. Disfruta tu juventud!"
    else:
        anios_100 = anio_actual + (100 - edad)
        mensaje = f"Cumpliras 100 años en el año {anios_100}"

    print(mensaje)

    # Guardar datos en la lista
    usuarios.append([nombre, edad, mensaje])

    # Preguntar si se desea ingresar otro usuario
    while True:
        otra = input("¿Quieres ingresar otra persona? (s/n): ").lower()
        if otra in ("s", "n"):
            break  # Salir del bucle principal
        else:
            print("Respuesta no valida. ¡Escribe!")

    if otra == "n":
        print("Programa terminaado. ¡Hasta luego!")
        break

    # Reporte final con tabulate

    tabla = tabulate(usuarios, headers=["Nombre", "Edad", "Mensaje"], tablefmt="fancy_grid")

print("\n === Reporte de usarios ingresados ===")
print(tabla)

# Guardamod el reporte  en un archivo

with open("reporte.txt", "w", encoding="utf-8") as archivo:
    archivo.write("=== Reporte de usuarios ingresados ===\n\n")
    archivo.write(tabla)

print("\n✅ Reporte guardado en reporte.txt")