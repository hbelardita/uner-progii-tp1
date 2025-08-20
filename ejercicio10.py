

def simplificar():
    # (a and b) or True siempre devuelve True sin importar a y b
    print((False and False) or True)
    print((True and False) or True)
    print((False and True) or True)
    print((True and True) or True)


simplificar()
