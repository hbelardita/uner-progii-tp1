

import impresiones

print("Ejercicio 1")
"""
Escribir un procedimiento realizar_calculo(). El mismo debe solicitar al
usuario seleccionar por consola la operación matemática deseada
(opciones: suma, resta, multiplicación, y división). Luego, debe solicitar
que se ingresen 2 números. Por último, debe imprimir el resultado.
Asumir que los valores ingresados son del tipo de datos correcto.
"""


def realizar_calculo():
    opciones_validas = ("1", "2", "3", "4")
    while True:
        print("="*40)
        print("Seleccione la operación que desea realizar:")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("-"*40)

        opcion = input("Ingrese su opción (1-4): ").strip()
        if opcion not in opciones_validas:
            print("Opción inválida. Por favor, seleccione una opción del 1 al 4.")
            continue
        break
    try:
        num1 = float(input("\nIngrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        match opcion:
            case "1":
                resultado = num1 + num2
            case "2":
                resultado = num1 - num2
            case "3":
                resultado = num1 * num2
            case "4":
                resultado = num1 / num2
        print(f"El resultado es {resultado}")
    except ZeroDivisionError:
        print(f"\nError: No se puede dividir {num1} por 0")
    except KeyboardInterrupt:
        print("\n\nOperación cancelada por el usuario.")
    except Exception as e:
        print(f"\nError inesperado: {e}")


realizar_calculo()


print("\nEjercicio 2")
"""
Escribir una función numero_en_orden_ascendente (numero) que retorne
True si los dígitos del número están ordenados de menor a mayor, y False
en caso contrario.
"""


def numero_en_orden_ascendente(numero):
    numero_str = str(numero)
    digitos = "".join(char for char in numero_str if char.isdigit())
    if len(digitos) < 2:
        return True
    for i in range(len(digitos) - 1):
        if digitos[i] > digitos[i + 1]:
            return False
    return True


print(numero_en_orden_ascendente(-123))
print(numero_en_orden_ascendente(12.34))
print(numero_en_orden_ascendente(-12.3))
print(numero_en_orden_ascendente(321))
print(numero_en_orden_ascendente(1))
print(numero_en_orden_ascendente(11234))

print("\nEjercicio 3")
"""
Escribir una función numeros_impares_juntos(entrada) que dada una lista de
números concatene los números impares en un string, separados por coma, y lo
retorne.
"""


def numeros_impares_juntos(entrada):
    if not entrada:
        return ""
    return ",".join(str(numero) for numero in entrada if numero % 2 != 0)


print(numeros_impares_juntos([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(numeros_impares_juntos([2, 4, 6]))
print(numeros_impares_juntos([]))
print(numeros_impares_juntos([1, 2, 3, 4, 5]))
print(numeros_impares_juntos([1.0, 2.5, 3.0]))


print("\nEjercicio 4")
"""
Escribir un procedimiento lista_elementos_en_comun(lista1, lista2) que imprima
los elementos en común que tienen las listas sin repetirlos
"""


def lista_elementos_en_comun(lista1, lista2):

    print(list(set(lista1) & set(lista2)))


lista_elementos_en_comun([1, 2, 3, 4, 5], [2, 4, 6, 8, 10])
lista_elementos_en_comun([1, 2, 3, 4, 5, 5], [3, 5, 7, 8, 1])


print("\nEjercicio 5")
"""
Escribir una función clave_valida(clave) que devuelva True en caso de superar
las siguientes validaciones sobre la clave proporcionada por el usuario:
a. Longitud entre 6 y 20 caracteres.
b. Debe contener al menos un número.
c. No puede contener espacios.
"""


def clave_valida(clave: str):
    LONGITUD_MINIMA = 6
    LONGITUD_MAXIMA = 20
    if not (LONGITUD_MINIMA <= len(clave) <= LONGITUD_MAXIMA):
        return False
    if not any(caracter.isdigit() for caracter in clave):
        return False
    if any(caracter.isspace() for caracter in clave):
        return False
    return True


print(clave_valida("abc123"))
print(clave_valida("abcd"))
print(clave_valida("abcdef ghi123"))
print(clave_valida("password123"))

print("\nEjercicio 6")

"""
Reescribir la siguiente función eliminando la sentencia if/else:
persona_mayor_de_edad(edad):
 if edad >= 18:
 return True
 else:
 return False
"""


def persona_mayor_de_edad(edad):
    return edad >= 18


print("edad 20 -> ", persona_mayor_de_edad(20))
print("edad 17 -> ", persona_mayor_de_edad(17))


print("\nEjercicio 7")
"""
Dado el siguiente script, escriba un procedimiento
declarar_comida_favorita(nombre_persona, nombre_comida) con el fin de
mejorar la legibilidad del mismo.
nombre = "Pablo"
comida_favorita = "pollo frito"
print("La comida favorita de " + nombre + " se llama: " + comida_favorita)
nombre = "Pedro"
comida_favorita = "canelones"
print("La comida favorita de " + nombre + " se llama: " + comida_favorita)
nombre = "Juan"
comida_favorita = "pizza"
print("La comida favorita de " + nombre + " se llama: " + comida_favorita)
"""


nombre = "Pablo"
comida_favorita = "pollo frito"
impresiones.declarar_comida_favorita(nombre, comida_favorita)
nombre = "Pedro"
comida_favorita = "canelones"
impresiones.declarar_comida_favorita(nombre, comida_favorita)
nombre = "Juan"
comida_favorita = "pizza"
impresiones.declarar_comida_favorita(nombre, comida_favorita)

print("\nEjercicio 9")
"""
Escribir una función cuenta_regresiva(entero_positivo) que imprima números
enteros empezando por el valor pasado por parámetro y llegando hasta 0.
Asumir que el número pasado por parámetro es un número entero positivo.
Utilizar recursividad para desarrollar la solución.
"""


def cuenta_regresiva(entero_positivo):
    if entero_positivo >= 0:
        print(entero_positivo)
        cuenta_regresiva(entero_positivo - 1)


cuenta_regresiva(4)
cuenta_regresiva(3)

print("\nEjercicio 10")
"""
Simplificar la siguiente expresión:
(a and b) or True
"""


def simplificar():

    print((False and False) or True)
    print((True and False) or True)
    print((False and True) or True)
    print((True and True) or True)


simplificar()
