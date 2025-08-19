
print("Ejercicio 3")


def numeros_impares_juntos(entrada):
    return ",".join([str(numero) for numero in entrada if numero % 2 != 0])


print(numeros_impares_juntos([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(numeros_impares_juntos([2, 4, 6]))
print(numeros_impares_juntos([1, 2, 3, 4, 5]))
