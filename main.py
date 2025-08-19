
def numero_en_orden_ascendente(numero):
    numero_str = list(numero)
    print(numero_str)
    # for i in range(len(numero_str) - 1):
    #     if numero_str[i] > numero_str[i + 1]:
    #         return False
    # return True


print(numero_en_orden_ascendente(1234))  # True
print(numero_en_orden_ascendente(1234.56))  # True
