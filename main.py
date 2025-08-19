
print("Ejercicio nro 1")


def realizar_calculo():
    print("Seleccione la operación que desea realizar:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    opcion = input("Opción: ")
    if opcion not in ("1", "2", "3", "4"):
        print("Opción inválida")
        return
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    match opcion:
        case "1":
            resultado = num1 + num2
        case "2":
            resultado = num1 - num2
        case "3":
            resultado = num1 * num2
        case "4":
            try:
                resultado = num1 / num2
            except ZeroDivisionError:
                print(f"Error al dividir {num1} por 0")
                return
    print(f"El resultado es {resultado}")


realizar_calculo()
