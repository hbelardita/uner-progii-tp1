

def lista_elementos_en_comun(lista1: list, lista2: list):
    # intersección de conjuntos para encontrar elementos comunes
    print(list(set(lista1) & set(lista2)))


# Ejemplo de uso
if __name__ == "__main__":
    lista1 = [1, 2, 3, 4, 5]
    lista2 = [3, 4, 5, 6, 7]
    lista_elementos_en_comun(lista1, lista2)
    lista_elementos_en_comun([1, 2, 3, 4, 5, 5], [3, 5, 7, 8, 1])
