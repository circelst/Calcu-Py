#Calculadora de Python
nombre = input('Ingresa tu nombre')
print('Bienvenidx ', nombre, '.')
import math

def calculadora():
    print("=== CALCULADORA PYTHON ===")
    print("1 - Suma")
    print("2 - Resta")
    print("3 - Multiplicación")
    print("4 - División")
    print("5 - Potencia")
    print("6 - Raíz cuadrada")
    print("0 - Salir")

    while True:
        opcion = input("\nElegí una operación: ")

        if opcion == "0":
            print("Calculadora cerrada.")
            break

        elif opcion in ["1", "2", "3", "4", "5"]:
            num1 = float(input("Ingresá el primer número: "))
            num2 = float(input("Ingresá el segundo número: "))

            if opcion == "1":
                resultado = num1 + num2
                print("Resultado:", resultado)

            elif opcion == "2":
                resultado = num1 - num2
                print("Resultado:", resultado)

            elif opcion == "3":
                resultado = num1 * num2
                print("Resultado:", resultado)

            elif opcion == "4":
                if num2 != 0:
                    resultado = num1 / num2
                    print("Resultado:", resultado)
                else:
                    print("Error: no se puede dividir por cero.")

            elif opcion == "5":
                resultado = num1 ** num2
                print("Resultado:", resultado)

        elif opcion == "6":
            num = float(input("Ingresá el número: "))

            if num >= 0:
                resultado = math.sqrt(num)
                print("Resultado:", resultado)
            else:
                print("Error: no existe raíz real de un número negativo.")

        else:
            print("Opción inválida. Elegí un número del menú.")


calculadora()