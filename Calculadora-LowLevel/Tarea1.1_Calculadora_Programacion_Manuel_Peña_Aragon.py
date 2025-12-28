''' Crear una calculadora basica de numeros enteros donde la multiplicación y la división vaya por bucles y repeticion
 de sumar y restas'''


def leer_entero(msg: str) -> int:
    # Pide números y valida que sean enteros y no decimales.
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("❗ Introduce un entero válido.")


# -------------- OPERACIONES MATEMATICAS -------------------
# Operacion suma
def sumar(numero1: int, numero2: int) -> int:
    return numero1 + numero2

# Operacion resta
def restar(numero1: int, numero2: int) -> int:
    return numero1 - numero2

# Logica para signos en multiplicación y división, aislandolos del signo

# Aisla el signo
def abs(x):
    return -x if x < 0 else x

# almacenar signo -1 si es negativo y 1 si es positivo o es cero.
def signo(x):
    return -1 if x < 0 else 1


# Multiplicacion por sumas repetidas
def multiplicacion_basica(numero1: int, numero2: int) -> int:
    # separar caso multiplicación con un 0, devuelve 0
    if numero1 == 0 or numero2 == 0:
        return 0

# ------------------ FIN BLOQUE OPERACIONES DISEÑADAS -------------------

    # Regla de signos de las multiplicaciones
    s = signo(numero1) * signo(numero2)
    n1 = abs(numero1)
    n2 = abs(numero2)

    # Calcula la multiplicación sumando n1, la cantidad de veces que sea n2
    resultado = 0
    for _ in range(n2):
        resultado = sumar(resultado, n1)

    #retorna el signo por si el resultado debe ser negativo por la regla de los signos
    return resultado if s > 0 else -resultado


# Division por restas repetidas
def division_basica(numero1: int, numero2: int):
    # Pedir de nuevo divisor si es negativo, pero permite dividendo negativo.
    while numero2 < 0:
        print("❗ Solo se permiten números positivos para la división.")

        numero2 = leer_entero("Introduce un número positivo como divisor: ")

# Excepcion error dividir entre 0
    if numero2 == 0:
        raise ZeroDivisionError("No se puede dividir por cero")

# Devolver 0 si este se intenta dividir por cualquier numero
    if numero1 == 0:
        return 0, 0

    #guardar signo como en la multiplicación
    s = signo(numero1) * signo(numero2)
    n1 = abs(numero1)
    n2 = abs(numero2)

    cociente = 0
    resto = n1

    #Resta al divisor el dividendo la cantidad de veces necesarias hasta que el dividendo sea mayor que el divisor.
    while resto >= n2:
        resto = restar(resto, n2)
        cociente = sumar(cociente, 1)

    if s < 0:
        cociente = -cociente
        if resto != 0:
            resto = -resto

    return cociente, resto


# ------------------ MENÚ DE CALCULADORA ------------------
def mostrar_menu():
    print("\n=== CALCULADORA ( Por bucles ) / ===")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar (por sumas repetidas)")
    print("4. Dividir (por restas repetidas)")
    print("0. Salir")


if __name__ == "__main__":
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ")

        if opcion == "0":
            print(" switch off ")
            break

        if opcion in {"1", "2", "3", "4"}:
            a = leer_entero("Introduce el primer número: ")
            b = leer_entero("Introduce el segundo número: ")

            try:
                if opcion == "1":
                    print(f"\n→ {a} + {b} = {sumar(a, b)}")

                elif opcion == "2":
                    print(f"\n→ {a} - {b} = {restar(a, b)}")

                elif opcion == "3":
                    print(f"\n→ {a} × {b} = {multiplicacion_basica(a, b)}")

                elif opcion == "4":
                    cociente, resto = division_basica(a, b)
                    print(f"\n→ {a} ÷ {b} = {cociente} (resto {resto})")

            except ZeroDivisionError as e:
                print(f"Error: {e}")

        else:
            print("❗ Opción no válida. Intenta de nuevo.")
