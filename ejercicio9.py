

def cuenta_regresiva(entero_positivo):
    if entero_positivo >= 0:
        print(entero_positivo)
        cuenta_regresiva(entero_positivo - 1)


cuenta_regresiva(10)
