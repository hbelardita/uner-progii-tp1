
print("Ejercicio 3")


def numeros_impares_juntos(entrada):
    SEPARADOR = ","
    def es_impar(x): return x % 2 != 0
    return SEPARADOR.join(map(str, filter(es_impar, entrada)))


print(numeros_impares_juntos([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(numeros_impares_juntos([2, 4, 6]))
print(numeros_impares_juntos([1, 2, 3, 4, 5]))
