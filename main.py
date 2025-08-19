print("Ejercicio 2")


def numero_en_orden_ascendente(numero):
    numero_str = str(numero).replace('.', '')
    for i in range(len(numero_str) - 1):
        if numero_str[i] > numero_str[i + 1]:
            return False
    return True


print(numero_en_orden_ascendente(1234))
print(numero_en_orden_ascendente(13579))
print(numero_en_orden_ascendente(321))
print(numero_en_orden_ascendente(11234))
