# El modulo del tiempo
import datetime

anio_actual = datetime.datetime.now().year

# Pedir datos al asuario
nombre = input("¿Como te llamas?")

# Pedir edad con manejo de errores
while True:
    try:
        edad = int(input("¿Cuántos años tienes? "))

        if edad < 0 or edad >= 500:
            print("Edad no válida. Intenta de nuevo.")
            continue
        break
    
    except ValueError:
        print("Por favor, ingresa un número válido para la edad.")

        # Logica principal
    if edad >= 100:
        print(
            f"Hola {nombre}, woow Ya tienes {edad} años. Eres un crack de la vida!")
        
    elif edad < 18:
        print(
            f"Hola {nombre}, tienes {edad} años. Disfruta de tu juventud mientras aprendas python!")
    
    else:
        anio_100 = anio_actual + (100 - edad)
        print(
            f"Cumpliras 100 años en el año {anio_100}")
